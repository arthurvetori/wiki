"""Implementações de referência para a seção de opções da wiki.

Código didático, com foco em clareza (não em velocidade). Depende só de
numpy e scipy. Cada função cita a página da wiki que explica a ideia.

Convenções:
    S   preço à vista (spot)          K   strike
    T   prazo em anos                 sigma  volatilidade anual (0.20 = 20%)
    r   juro doméstico contínuo       q   juro estrangeiro (FX) ou dividend yield
    cp  +1 para call, -1 para put

Rode os testes com:  python -m pytest opcoes/codigo  (ou python opcoes/codigo/test_opcoes.py)
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.stats import norm

N = norm.cdf
n = norm.pdf


# ---------------------------------------------------------------------------
# 1. Black-Scholes generalizado (Black-Scholes-Merton / Garman-Kohlhagen / Black-76)
#    Wiki: opcoes/modelos/black-scholes.md
# ---------------------------------------------------------------------------

def _d1d2(S, K, T, r, q, sigma):
    F = S * math.exp((r - q) * T)
    sd = sigma * math.sqrt(T)
    d1 = (math.log(F / K) + 0.5 * sd * sd) / sd
    return d1, d1 - sd


def bs_price(S, K, T, r, q, sigma, cp=1):
    """Preço europeu. q = dividend yield (ações) ou juro estrangeiro (FX: Garman-Kohlhagen)."""
    if T <= 0 or sigma <= 0:
        F = S * math.exp((r - q) * max(T, 0.0))
        return math.exp(-r * max(T, 0.0)) * max(cp * (F - K), 0.0)
    d1, d2 = _d1d2(S, K, T, r, q, sigma)
    return cp * (S * math.exp(-q * T) * N(cp * d1) - K * math.exp(-r * T) * N(cp * d2))


def black76_price(F, K, T, df, sigma, cp=1):
    """Black (1976): opção sobre futuro/forward F, descontada pelo fator df."""
    sd = sigma * math.sqrt(T)
    d1 = (math.log(F / K) + 0.5 * sd * sd) / sd
    d2 = d1 - sd
    return df * cp * (F * N(cp * d1) - K * N(cp * d2))


@dataclass
class Greeks:
    delta: float   # dV/dS
    gamma: float   # d2V/dS2
    vega: float    # dV/dsigma (por 1.00 de vol; divida por 100 para "por ponto")
    theta: float   # dV/dt (por ano; divida por 365 para "por dia")
    rho: float     # dV/dr
    vanna: float   # d2V/dS dsigma
    volga: float   # d2V/dsigma2 (também chamado vomma)


def bs_greeks(S, K, T, r, q, sigma, cp=1) -> Greeks:
    """Gregas analíticas. Wiki: opcoes/conceitos/gregas.md"""
    d1, d2 = _d1d2(S, K, T, r, q, sigma)
    sqT = math.sqrt(T)
    dq, dr = math.exp(-q * T), math.exp(-r * T)
    delta = cp * dq * N(cp * d1)
    gamma = dq * n(d1) / (S * sigma * sqT)
    vega = S * dq * n(d1) * sqT
    theta = (-S * dq * n(d1) * sigma / (2 * sqT)
             + cp * q * S * dq * N(cp * d1)
             - cp * r * K * dr * N(cp * d2))
    rho = cp * K * T * dr * N(cp * d2)
    vanna = -dq * n(d1) * d2 / sigma
    volga = vega * d1 * d2 / sigma
    return Greeks(delta, gamma, vega, theta, rho, vanna, volga)


def implied_vol(price, S, K, T, r, q, cp=1, lo=1e-6, hi=5.0):
    """Volatilidade implícita por Brent (robusto). Wiki: opcoes/conceitos/volatilidade-implicita.md

    Levanta ValueError se o preço violar os limites de não arbitragem.
    """
    intrinsic = bs_price(S, K, T, r, q, 1e-12, cp)
    upper = S * math.exp(-q * T) if cp == 1 else K * math.exp(-r * T)
    if not (intrinsic - 1e-12 <= price <= upper + 1e-12):
        raise ValueError("preço fora dos limites de não arbitragem")
    return brentq(lambda s: bs_price(S, K, T, r, q, s, cp) - price, lo, hi, xtol=1e-12)


# ---------------------------------------------------------------------------
# 2. Árvore binomial (Cox-Ross-Rubinstein), europeia e americana
#    Wiki: opcoes/modelos/binomial.md
# ---------------------------------------------------------------------------

def crr_price(S, K, T, r, q, sigma, cp=1, steps=500, american=False):
    dt = T / steps
    u = math.exp(sigma * math.sqrt(dt))
    d = 1.0 / u
    p = (math.exp((r - q) * dt) - d) / (u - d)      # probabilidade neutra ao risco
    disc = math.exp(-r * dt)
    j = np.arange(steps + 1)
    ST = S * u ** j * d ** (steps - j)
    V = np.maximum(cp * (ST - K), 0.0)
    for i in range(steps - 1, -1, -1):
        V = disc * (p * V[1:] + (1 - p) * V[:-1])
        if american:
            Si = S * u ** np.arange(i + 1) * d ** (i - np.arange(i + 1))
            V = np.maximum(V, cp * (Si - K))
    return float(V[0])


# ---------------------------------------------------------------------------
# 3. Volatilidade histórica (realizada) e previsão
#    Wiki: opcoes/conceitos/volatilidade-historica.md
# ---------------------------------------------------------------------------

def vol_close_to_close(close, periods_per_year=252, zero_mean=True):
    r = np.diff(np.log(np.asarray(close, float)))
    if zero_mean:   # convenção de mercado: média zero
        return math.sqrt(np.mean(r ** 2) * periods_per_year)
    return float(np.std(r, ddof=1) * math.sqrt(periods_per_year))


def vol_parkinson(high, low, periods_per_year=252):
    hl = np.log(np.asarray(high, float) / np.asarray(low, float))
    return math.sqrt(np.mean(hl ** 2) / (4 * math.log(2)) * periods_per_year)


def vol_garman_klass(open_, high, low, close, periods_per_year=252):
    o, h, l, c = (np.asarray(x, float) for x in (open_, high, low, close))
    term = 0.5 * np.log(h / l) ** 2 - (2 * math.log(2) - 1) * np.log(c / o) ** 2
    return math.sqrt(np.mean(term) * periods_per_year)


def vol_ewma(close, lam=0.94, periods_per_year=252):
    """EWMA (RiskMetrics). Devolve a vol anualizada mais recente."""
    r = np.diff(np.log(np.asarray(close, float)))
    var = r[0] ** 2
    for x in r[1:]:
        var = lam * var + (1 - lam) * x * x
    return math.sqrt(var * periods_per_year)


def garch11_forecast(omega, alpha, beta, var_now, horizon):
    """Variância média prevista por um GARCH(1,1) para os próximos `horizon` períodos.

    Mostra a reversão à média: a previsão converge para omega/(1-alpha-beta).
    """
    long_run = omega / (1 - alpha - beta)
    k = alpha + beta
    path = [long_run + k ** h * (var_now - long_run) for h in range(horizon)]
    return float(np.mean(path))


def forward_vol(sigma1, t1, sigma2, t2):
    """Vol forward entre t1 e t2 (aditividade da variância). Wiki: opcoes/conceitos/estrutura-a-termo-vol.md"""
    fv = (sigma2 ** 2 * t2 - sigma1 ** 2 * t1) / (t2 - t1)
    if fv < 0:
        raise ValueError("variância forward negativa: estrutura a termo com arbitragem de calendário")
    return math.sqrt(fv)


# ---------------------------------------------------------------------------
# 4. Convenções de FX: strike a partir do delta, ATM delta-neutral
#    Wiki: opcoes/conceitos/convencoes-fx.md
# ---------------------------------------------------------------------------

def fx_forward(S, T, rd, rf):
    return S * math.exp((rd - rf) * T)


def fx_delta(S, K, T, rd, rf, sigma, cp=1, spot=False, premium_adjusted=False):
    """Delta nas quatro convenções de mercado (spot/forward x pips/premium-adjusted)."""
    F = fx_forward(S, T, rd, rf)
    sd = sigma * math.sqrt(T)
    d1 = (math.log(F / K) + 0.5 * sd * sd) / sd
    d2 = d1 - sd
    delta = cp * N(cp * d2) * K / F if premium_adjusted else cp * N(cp * d1)
    return delta * math.exp(-rf * T) if spot else delta


def fx_strike_from_delta(delta, S, T, rd, rf, sigma, cp=1, spot=False, premium_adjusted=False):
    """Inverte o delta para achar o strike (25-delta call, 10-delta put...)."""
    F = fx_forward(S, T, rd, rf)
    sd = sigma * math.sqrt(T)
    if not premium_adjusted:
        dd = delta / math.exp(-rf * T) if spot else delta
        return F * math.exp(-cp * norm.ppf(cp * dd) * sd + 0.5 * sd * sd)
    f = lambda K: fx_delta(S, K, T, rd, rf, sigma, cp, spot, True) - delta
    lo, hi = F * math.exp(-10 * sd), F * math.exp(10 * sd)
    if cp == 1:
        # O delta premium-adjusted da call, (K/F)N(d2), não é monotônico em K: sobe e depois cai.
        # O máximo está onde N(d2) = n(d2)/sd. A convenção de mercado usa o ramo à direita do máximo.
        d2 = lambda K: (math.log(F / K) - 0.5 * sd * sd) / sd
        lo = brentq(lambda K: N(d2(K)) - n(d2(K)) / sd, lo, hi)
    return brentq(f, lo, hi)


def fx_atm_dns_strike(S, T, rd, rf, sigma, premium_adjusted=False):
    """Strike do straddle delta-neutral (convenção ATM mais comum em FX)."""
    F = fx_forward(S, T, rd, rf)
    sign = -1 if premium_adjusted else 1
    return F * math.exp(sign * 0.5 * sigma * sigma * T)


def smile_from_quotes(atm, rr25, bf25):
    """Aproximação usual: vol do 25-delta call e put a partir de ATM, RR e butterfly (smile strangle)."""
    return atm + bf25 + 0.5 * rr25, atm + bf25 - 0.5 * rr25


# ---------------------------------------------------------------------------
# 5. Vanna-volga (Castagna-Mercurio): smile consistente a partir de 3 pilares
#    Wiki: opcoes/modelos/vanna-volga.md
# ---------------------------------------------------------------------------

def vanna_volga_price(K, S, T, rd, rf, strikes, vols, cp=1):
    """Preço de uma vanilla de strike K usando 3 pilares (K1<K2<K3, vols de mercado).

    Monta a carteira dos 3 pilares que replica vega, vanna e volga da opção-alvo
    (avaliada à vol ATM = vols[1]) e soma o custo de mercado dessa carteira.
    Por construção, reproduz exatamente o preço dos 3 pilares.
    """
    s0 = vols[1]
    g = lambda k: bs_greeks(S, k, T, rd, rf, s0, cp)
    A = np.array([[g(k).vega for k in strikes],
                  [g(k).vanna for k in strikes],
                  [g(k).volga for k in strikes]])
    tgt = g(K)
    w = np.linalg.solve(A, np.array([tgt.vega, tgt.vanna, tgt.volga]))
    mkt_minus_bs = np.array([bs_price(S, k, T, rd, rf, v, cp) - bs_price(S, k, T, rd, rf, s0, cp)
                             for k, v in zip(strikes, vols)])
    return bs_price(S, K, T, rd, rf, s0, cp) + float(w @ mkt_minus_bs)


def vanna_volga_vol(K, S, T, rd, rf, strikes, vols):
    p = vanna_volga_price(K, S, T, rd, rf, strikes, vols, 1)
    return implied_vol(p, S, K, T, rd, rf, 1)


# ---------------------------------------------------------------------------
# 6. SABR (Hagan et al. 2002): fórmula assintótica de vol implícita lognormal
#    Wiki: opcoes/modelos/sabr.md
# ---------------------------------------------------------------------------

def sabr_vol(F, K, T, alpha, beta, rho, nu):
    if abs(F - K) < 1e-12 * F:   # caso ATM
        Fb = F ** (1 - beta)
        return (alpha / Fb) * (1 + (((1 - beta) ** 2 / 24) * alpha ** 2 / Fb ** 2
                                    + 0.25 * rho * beta * nu * alpha / Fb
                                    + (2 - 3 * rho ** 2) / 24 * nu ** 2) * T)
    logFK = math.log(F / K)
    FKb = (F * K) ** ((1 - beta) / 2)
    z = (nu / alpha) * FKb * logFK
    if abs(z) < 1e-10:            # nu -> 0 ou K -> F: z/x(z) -> 1
        zx = 1.0
    else:
        zx = z / math.log((math.sqrt(1 - 2 * rho * z + z * z) + z - rho) / (1 - rho))
    denom = FKb * (1 + (1 - beta) ** 2 / 24 * logFK ** 2 + (1 - beta) ** 4 / 1920 * logFK ** 4)
    corr = 1 + (((1 - beta) ** 2 / 24) * alpha ** 2 / FKb ** 2
                + 0.25 * rho * beta * nu * alpha / FKb
                + (2 - 3 * rho ** 2) / 24 * nu ** 2) * T
    return (alpha / denom) * zx * corr


# ---------------------------------------------------------------------------
# 7. Heston (1993) por função característica (forma "little trap" de Albrecher et al.)
#    Wiki: opcoes/modelos/heston.md
# ---------------------------------------------------------------------------

def _heston_cf(u, T, kappa, theta, xi, rho, v0):
    """Função característica de ln(S_T/F) sob a medida neutra ao risco."""
    iu = 1j * u
    d = np.sqrt((rho * xi * iu - kappa) ** 2 + xi ** 2 * (iu + u * u))
    g = (kappa - rho * xi * iu - d) / (kappa - rho * xi * iu + d)
    e = np.exp(-d * T)
    C = kappa * theta / xi ** 2 * ((kappa - rho * xi * iu - d) * T - 2 * np.log((1 - g * e) / (1 - g)))
    D = (kappa - rho * xi * iu - d) / xi ** 2 * (1 - e) / (1 - g * e)
    return np.exp(C + D * v0)


def heston_price(S, K, T, r, q, kappa, theta, xi, rho, v0, cp=1):
    """Call/put europeia no Heston. kappa: velocidade de reversão; theta: variância de longo prazo;
    xi: vol da vol; rho: correlação spot-vol; v0: variância inicial."""
    F = S * math.exp((r - q) * T)
    k = math.log(K / F)
    cf = lambda u: _heston_cf(u, T, kappa, theta, xi, rho, v0)
    P1 = 0.5 + 1 / math.pi * quad(lambda u: (np.exp(-1j * u * k) * cf(u - 1j) / (1j * u)).real, 1e-8, 200, limit=500)[0]
    P2 = 0.5 + 1 / math.pi * quad(lambda u: (np.exp(-1j * u * k) * cf(u) / (1j * u)).real, 1e-8, 200, limit=500)[0]
    call = math.exp(-r * T) * (F * P1 - K * P2)
    return call if cp == 1 else call - math.exp(-r * T) * (F - K)


# ---------------------------------------------------------------------------
# 8. Volatilidade local de Dupire a partir de uma superfície de vol implícita
#    Wiki: opcoes/modelos/volatilidade-local.md
# ---------------------------------------------------------------------------

def dupire_local_vol(iv_func, S, K, T, r, q, h_y=1e-3, h_t=1e-4):
    """Vol local por diferenças finitas na variância total w(y,T)=iv^2*T, y=ln(K/F) (forma de Gatheral).

    iv_func(K, T) devolve a vol implícita. Superfície precisa ser lisa e sem arbitragem.
    """
    F = lambda t: S * math.exp((r - q) * t)
    w = lambda y, t: iv_func(F(t) * math.exp(y), t) ** 2 * t
    y = math.log(K / F(T))
    w0 = w(y, T)
    dw_dt = (w(y, T + h_t) - w(y, T - h_t)) / (2 * h_t)
    dw_dy = (w(y + h_y, T) - w(y - h_y, T)) / (2 * h_y)
    d2w_dy2 = (w(y + h_y, T) - 2 * w0 + w(y - h_y, T)) / h_y ** 2
    denom = (1 - y / w0 * dw_dy + 0.25 * (-0.25 - 1 / w0 + y * y / w0 ** 2) * dw_dy ** 2 + 0.5 * d2w_dy2)
    return math.sqrt(dw_dt / denom)


# ---------------------------------------------------------------------------
# 9. Monte Carlo (GBM) com variáveis antitéticas
#    Wiki: opcoes/modelos/metodos-numericos.md
# ---------------------------------------------------------------------------

def mc_european(S, K, T, r, q, sigma, cp=1, paths=200_000, seed=0):
    rng = np.random.default_rng(seed)
    z = rng.standard_normal(paths // 2)
    z = np.concatenate([z, -z])
    ST = S * np.exp((r - q - 0.5 * sigma ** 2) * T + sigma * math.sqrt(T) * z)
    pay = np.maximum(cp * (ST - K), 0.0) * math.exp(-r * T)
    return float(pay.mean()), float(pay.std(ddof=1) / math.sqrt(paths))


def hedge_pnl_simulation(S, K, T, r, sigma_implied, sigma_realized, steps=252, paths=2000, seed=1):
    """P&L de vender uma call à vol implícita e fazer hedge de delta (à vol implícita) sob a vol realizada.

    Ilustra a regra de Natenberg: quem mantém a posição até o vencimento ganha ou perde
    conforme a vol realizada, não a implícita. Wiki: opcoes/conceitos/hedge-dinamico.md
    """
    rng = np.random.default_rng(seed)
    dt = T / steps
    pnl = np.empty(paths)
    for p in range(paths):
        s = S
        cash = bs_price(S, K, T, r, 0.0, sigma_implied, 1)   # prêmio recebido
        delta = bs_greeks(S, K, T, r, 0.0, sigma_implied, 1).delta
        cash -= delta * s
        for i in range(1, steps + 1):
            s *= math.exp((r - 0.5 * sigma_realized ** 2) * dt + sigma_realized * math.sqrt(dt) * rng.standard_normal())
            cash *= math.exp(r * dt)
            tau = T - i * dt
            new_delta = bs_greeks(s, K, tau, r, 0.0, sigma_implied, 1).delta if tau > 1e-12 else float(s > K)
            cash -= (new_delta - delta) * s
            delta = new_delta
        pnl[p] = cash + delta * s - max(s - K, 0.0)
    return float(pnl.mean()), float(pnl.std(ddof=1))
