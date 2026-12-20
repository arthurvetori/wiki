"""Implementações de referência para a seção de renda fixa da wiki.

Baseado nos temas de Martellini, Priaulet & Priaulet (2003), *Fixed-Income Securities*.
Código didático (clareza antes de velocidade); depende só de numpy e scipy.

Convenções:
    taxas em decimal (0.05 = 5%); prazos em anos; preços por 100 de face;
    "zero" = taxa zero-cupom com capitalização contínua, salvo indicação.

Testes: python renda-fixa/codigo/test_renda_fixa.py
"""
from __future__ import annotations

import math

import numpy as np
from scipy.optimize import brentq, least_squares
from scipy.stats import norm

N = norm.cdf


# ---------------------------------------------------------------------------
# 1. Preço, yield e medidas de risco de um título (taxa composta `freq` vezes ao ano)
#    Wiki: renda-fixa/conceitos/precos-e-taxas.md, duration-e-convexidade.md
# ---------------------------------------------------------------------------

def cashflows(coupon, maturity, freq=1, face=100.0):
    """Datas (anos) e fluxos de um título com cupom fixo, na data de cupom (sem accrued)."""
    n = int(round(maturity * freq))
    t = np.arange(1, n + 1) / freq
    cf = np.full(n, face * coupon / freq)
    cf[-1] += face
    return t, cf


def bond_price(coupon, maturity, y, freq=1, face=100.0):
    t, cf = cashflows(coupon, maturity, freq, face)
    return float(np.sum(cf / (1 + y / freq) ** (t * freq)))


def bond_yield(price, coupon, maturity, freq=1, face=100.0):
    """Yield to maturity: a taxa única que iguala o valor presente ao preço."""
    return brentq(lambda y: bond_price(coupon, maturity, y, freq, face) - price, -0.5, 2.0, xtol=1e-14)


def bond_risk(coupon, maturity, y, freq=1, face=100.0):
    """Duration de Macaulay, modificada, $duration, DV01 e convexidade."""
    t, cf = cashflows(coupon, maturity, freq, face)
    disc = (1 + y / freq) ** (-t * freq)
    pv = cf * disc
    P = pv.sum()
    mac = float((t * pv).sum() / P)
    mod = mac / (1 + y / freq)
    dollar_dur = mod * P                      # -dP/dy
    dv01 = dollar_dur * 1e-4                  # variação de preço por 1 bp
    conv = float((pv * t * (t + 1 / freq)).sum() / (P * (1 + y / freq) ** 2))
    return dict(price=float(P), macaulay=mac, modified=mod, dollar_duration=dollar_dur, dv01=dv01, convexity=conv)


def price_change_approx(mod_dur, convexity, dy):
    """Variação percentual aproximada: -D·dy + ½·C·dy²."""
    return -mod_dur * dy + 0.5 * convexity * dy * dy


def duration_hedge_ratio(dollar_dur_portfolio, dollar_dur_hedge):
    """Quantidade do instrumento de hedge (negativa = vender) que zera a $duration."""
    return -dollar_dur_portfolio / dollar_dur_hedge


# ---------------------------------------------------------------------------
# 2. Curva zero: fatores de desconto, forwards, bootstrapping, Nelson-Siegel(-Svensson)
#    Wiki: renda-fixa/conceitos/curva-zero.md
# ---------------------------------------------------------------------------

def df_from_zero(z, t):
    return math.exp(-z * t)


def forward_rate(z1, t1, z2, t2):
    """Forward contínua entre t1 e t2 a partir de zeros contínuas."""
    return (z2 * t2 - z1 * t1) / (t2 - t1)


def bootstrap_annual(coupons, prices, face=100.0):
    """Bootstrapping com títulos de cupom anual e vencimentos 1, 2, ..., n anos.

    Devolve os fatores de desconto B(1..n). Método direto: exato, mas sensível a ruído
    e exige um título por vencimento.
    """
    dfs = []
    for i, (c, p) in enumerate(zip(coupons, prices)):
        cpn = face * c
        known = cpn * sum(dfs)
        dfs.append((p - known) / (face + cpn))
    return np.array(dfs)


def nelson_siegel(t, b0, b1, b2, tau):
    t = np.asarray(t, float)
    x = t / tau
    f1 = (1 - np.exp(-x)) / x
    return b0 + b1 * f1 + b2 * (f1 - np.exp(-x))


def svensson(t, b0, b1, b2, b3, tau1, tau2):
    t = np.asarray(t, float)
    x2 = t / tau2
    f2 = (1 - np.exp(-x2)) / x2
    return nelson_siegel(t, b0, b1, b2, tau1) + b3 * (f2 - np.exp(-x2))


def fit_nelson_siegel(maturities, zero_rates, x0=(0.04, -0.02, 0.01, 2.0)):
    """Ajuste por mínimos quadrados nas taxas (método indireto, robusto a ruído)."""
    res = least_squares(lambda p: nelson_siegel(maturities, *p) - zero_rates, x0,
                        bounds=([-1, -1, -1, 0.05], [1, 1, 1, 30]))
    return res.x


def price_from_curve(coupon, maturity, zero_func, freq=1, face=100.0):
    t, cf = cashflows(coupon, maturity, freq, face)
    return float(np.sum(cf * np.exp(-zero_func(t) * t)))


def par_yield(dfs_by_period, freq=1):
    """Taxa de cupom que faz o título valer par, dados os fatores de desconto de cada data de cupom."""
    d = np.asarray(dfs_by_period, float)
    return freq * (1 - d[-1]) / d.sum()


# ---------------------------------------------------------------------------
# 3. Fatores da curva: PCA e sensibilidades de Nelson-Siegel
#    Wiki: renda-fixa/conceitos/hedge-por-fatores.md
# ---------------------------------------------------------------------------

def pca_curve(changes):
    """PCA de variações da curva (linhas = datas, colunas = vértices).

    Devolve (variância explicada por componente, loadings em colunas).
    """
    X = np.asarray(changes, float)
    X = X - X.mean(axis=0)
    cov = np.cov(X, rowvar=False)
    vals, vecs = np.linalg.eigh(cov)
    order = np.argsort(vals)[::-1]
    vals, vecs = vals[order], vecs[:, order]
    for k in range(vecs.shape[1]):     # sinal: nível positivo na média
        if vecs[:, k].sum() < 0:
            vecs[:, k] *= -1
    return vals / vals.sum(), vecs


def ns_factor_durations(coupon, maturity, params, freq=1, face=100.0, h=1e-5):
    """$durations em relação a β0 (nível), β1 (inclinação) e β2 (curvatura) de Nelson-Siegel."""
    out = []
    for k in range(3):
        up, dn = list(params), list(params)
        up[k] += h
        dn[k] -= h
        pu = price_from_curve(coupon, maturity, lambda t: nelson_siegel(t, *up), freq, face)
        pd = price_from_curve(coupon, maturity, lambda t: nelson_siegel(t, *dn), freq, face)
        out.append(-(pu - pd) / (2 * h))
    return np.array(out)


def butterfly_weights(price_s, dd_s, price_m, dd_m, price_l, dd_l, q_m=-1.0):
    """Butterfly cash-neutral e $duration-neutral: dado q_m do miolo, acha as asas (q_s, q_l).

    Resolve  q_s P_s + q_l P_l = -q_m P_m  e  q_s D_s + q_l D_l = -q_m D_m.
    """
    A = np.array([[price_s, price_l], [dd_s, dd_l]])
    b = -q_m * np.array([price_m, dd_m])
    q_s, q_l = np.linalg.solve(A, b)
    return float(q_s), float(q_l)


# ---------------------------------------------------------------------------
# 4. Swaps
#    Wiki: renda-fixa/conceitos/swaps.md
# ---------------------------------------------------------------------------

def swap_rate(dfs, accruals):
    """Taxa swap par: (1 - B(T_n)) / Σ δ_i B(T_i)."""
    dfs, acc = np.asarray(dfs, float), np.asarray(accruals, float)
    return (1 - dfs[-1]) / np.sum(acc * dfs)


def swap_value_payer(fixed_rate, dfs, accruals, notional=1.0):
    """Valor de pagar fixo e receber flutuante (perna flutuante vale 1 - B(T_n) no início)."""
    dfs, acc = np.asarray(dfs, float), np.asarray(accruals, float)
    return notional * ((1 - dfs[-1]) - fixed_rate * np.sum(acc * dfs))


# ---------------------------------------------------------------------------
# 5. Futuros de títulos: fator de conversão, CTD, repo implícito
#    Wiki: renda-fixa/conceitos/futuros-e-ctd.md
# ---------------------------------------------------------------------------

def conversion_factor(coupon, years_to_maturity, notional_coupon=0.06, freq=2):
    """Fator de conversão simplificado: preço (por 1) do título a uma yield igual ao cupom nocional."""
    whole = math.floor(years_to_maturity * freq) / freq
    return bond_price(coupon, whole, notional_coupon, freq) / 100.0


def cheapest_to_deliver(futures_price, bonds):
    """bonds: lista de dicts com 'clean' (preço limpo) e 'cf'. Escolhe o que maximiza F·CF − preço."""
    gains = [futures_price * b["cf"] - b["clean"] for b in bonds]
    return int(np.argmax(gains)), gains


def implied_repo(clean, accrued_now, futures_price, cf, accrued_delivery, days, coupon_paid=0.0, basis=360):
    """Repo implícito simples (sem reinvestimento de cupom no meio): retorno de comprar o título e vender o futuro."""
    cost = clean + accrued_now
    proceeds = futures_price * cf + accrued_delivery + coupon_paid
    return (proceeds / cost - 1) * basis / days


# ---------------------------------------------------------------------------
# 6. Modelos de taxa curta: Vasicek, CIR e árvore de Ho-Lee calibrada à curva
#    Wiki: renda-fixa/modelos/*.md
# ---------------------------------------------------------------------------

def vasicek_zcb(r0, a, b, sigma, T):
    """Preço do zero-cupom no Vasicek: dr = a(b - r)dt + σ dW."""
    B = (1 - math.exp(-a * T)) / a
    A = math.exp((b - sigma ** 2 / (2 * a ** 2)) * (B - T) - sigma ** 2 * B ** 2 / (4 * a))
    return A * math.exp(-B * r0)


def cir_zcb(r0, a, b, sigma, T):
    """Preço do zero-cupom no CIR: dr = a(b - r)dt + σ √r dW."""
    g = math.sqrt(a * a + 2 * sigma * sigma)
    den = (g + a) * (math.exp(g * T) - 1) + 2 * g
    B = 2 * (math.exp(g * T) - 1) / den
    lnA = (2 * a * b / sigma ** 2) * (math.log(2 * g) + (a + g) * T / 2 - math.log(den))   # em log: estável
    return math.exp(lnA - B * r0)


class HoLeeTree:
    """Árvore binomial recombinante de taxa curta (Ho-Lee, aditiva), calibrada à curva zero.

    r(i, j) = θ_i + σ·√Δt·(2j − i), j = 0..i, com probabilidade 1/2.
    Os θ_i são escolhidos por indução para frente (preços de Arrow-Debreu) para que a árvore
    reprecifique exatamente os zero-cupons de mercado. `shift` soma um spread constante
    (usado no OAS).
    """

    def __init__(self, zero_func, T, steps, sigma):
        self.dt = T / steps
        self.steps = steps
        self.sigma = sigma
        dt = self.dt
        mkt_df = [math.exp(-zero_func((i + 1) * dt) * (i + 1) * dt) for i in range(steps)]
        self.theta = np.zeros(steps)
        Q = np.array([1.0])                          # preços de Arrow-Debreu no passo i
        for i in range(steps):
            j = np.arange(i + 1)
            spread = sigma * math.sqrt(dt) * (2 * j - i)
            f = lambda th: float(np.sum(Q * np.exp(-(th + spread) * dt))) - mkt_df[i]
            self.theta[i] = brentq(f, -1.0, 1.0)
            disc = Q * np.exp(-(self.theta[i] + spread) * dt)
            Qn = np.zeros(i + 2)
            Qn[:-1] += 0.5 * disc
            Qn[1:] += 0.5 * disc
            Q = Qn

    def rates(self, i, shift=0.0):
        j = np.arange(i + 1)
        return self.theta[i] + self.sigma * math.sqrt(self.dt) * (2 * j - i) + shift

    def price_bond(self, coupon, face=100.0, freq=1, call_price=None, put_price=None, first_call_step=0, shift=0.0):
        """Título com cupom (datas de cupom alinhadas aos passos), opcionalmente callable/putable.

        No vencimento vale face + cupom. Em cada data de cupom, o valor ex-cupom é limitado
        por cima pelo preço de call (emissor recompra) e por baixo pelo de put (investidor devolve).
        """
        steps_per_cpn = int(round(1 / (freq * self.dt)))
        cpn = face * coupon / freq
        V = np.full(self.steps + 1, face + cpn)
        for i in range(self.steps - 1, -1, -1):
            r = self.rates(i, shift)
            V = 0.5 * (V[1:] + V[:-1]) * np.exp(-r * self.dt)
            if i > 0 and i % steps_per_cpn == 0:      # data de cupom: aplica opções ex-cupom e soma o cupom
                if call_price is not None and i >= first_call_step:
                    V = np.minimum(V, call_price)
                if put_price is not None and i >= first_call_step:
                    V = np.maximum(V, put_price)
                V = V + cpn
        return float(V[0])


def oas(market_price, tree: HoLeeTree, **bond_kwargs):
    """Option-adjusted spread: spread constante somado a todas as taxas da árvore que iguala o preço de mercado."""
    return brentq(lambda s: tree.price_bond(shift=s, **bond_kwargs) - market_price, -0.2, 0.2, xtol=1e-12)


def effective_duration(price_fn, dy=1e-4):
    """Duration e convexidade efetivas a partir de reprecificações com a curva deslocada ±dy."""
    p0, pu, pd = price_fn(0.0), price_fn(dy), price_fn(-dy)
    return (pd - pu) / (2 * p0 * dy), (pu + pd - 2 * p0) / (p0 * dy * dy)


# ---------------------------------------------------------------------------
# 7. Opções de juros: Black-76 para caplets e swaptions
#    Wiki: renda-fixa/modelos/black-76-caps-swaptions.md
# ---------------------------------------------------------------------------

def black76(F, K, T, sigma, cp=1):
    sd = sigma * math.sqrt(T)
    d1 = (math.log(F / K) + 0.5 * sd * sd) / sd
    return cp * (F * N(cp * d1) - K * N(cp * (d1 - sd)))


def caplet(F, K, T_fix, accrual, df_pay, sigma, notional=1.0, floor=False):
    """Caplet (ou floorlet) sobre a forward F que fixa em T_fix e paga em T_fix+accrual."""
    return notional * accrual * df_pay * black76(F, K, T_fix, sigma, -1 if floor else 1)


def swaption(F_swap, K, T_exp, annuity, sigma, notional=1.0, payer=True):
    """Swaption europeia no Black-76: anuidade × Black(F_swap, K)."""
    return notional * annuity * black76(F_swap, K, T_exp, sigma, 1 if payer else -1)


# ---------------------------------------------------------------------------
# 8. Crédito: Merton (estrutural) e intensidade (forma reduzida)
#    Wiki: renda-fixa/modelos/modelos-de-credito.md
# ---------------------------------------------------------------------------

def merton(V0, D, T, r, sigma_v):
    """Ações = call sobre os ativos; dívida = D·e^(-rT) − put. Devolve equity, dívida, spread e PD neutra ao risco."""
    sd = sigma_v * math.sqrt(T)
    d1 = (math.log(V0 / D) + (r + 0.5 * sigma_v ** 2) * T) / sd
    d2 = d1 - sd
    equity = V0 * N(d1) - D * math.exp(-r * T) * N(d2)
    debt = V0 - equity
    y = -math.log(debt / D) / T
    return dict(equity=equity, debt=debt, spread=y - r, pd_rn=float(N(-d2)))


def implied_default_prob(spread, recovery):
    """Aproximação de forma reduzida: spread ≈ λ·(1 − R)  ⇒  λ = spread / (1 − R)."""
    return spread / (1 - recovery)


def risky_zcb(T, r, hazard, recovery):
    """Zero-cupom com risco: recuperação de valor de mercado (spread = λ(1−R))."""
    return math.exp(-(r + hazard * (1 - recovery)) * T)


# ---------------------------------------------------------------------------
# 9. MBS: pass-through com pré-pagamento constante (CPR)
#    Wiki: renda-fixa/conceitos/mbs-e-abs.md
# ---------------------------------------------------------------------------

def smm_from_cpr(cpr):
    return 1 - (1 - cpr) ** (1 / 12)


def passthrough_cashflows(balance, wac, months, cpr):
    """Fluxos mensais de um pool amortizável com taxa de pré-pagamento anual constante."""
    rate = wac / 12
    smm = smm_from_cpr(cpr)
    bal = balance
    flows = []
    for m in range(months):
        remaining = months - m
        pmt = bal * rate / (1 - (1 + rate) ** -remaining) if rate > 0 else bal / remaining
        interest = bal * rate
        sched = pmt - interest
        prepay = (bal - sched) * smm
        principal = sched + prepay
        flows.append((m + 1, interest, principal))
        bal -= principal
        if bal <= 1e-9:
            break
    return flows


def weighted_average_life(flows):
    num = sum(m / 12 * p for m, _, p in flows)
    den = sum(p for _, _, p in flows)
    return num / den
