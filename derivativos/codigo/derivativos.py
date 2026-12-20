"""Implementações de referência para a seção de derivativos (Hull) e XVA da wiki.

Baseado em Hull, *Options, Futures, and Other Derivatives*, 11ª ed. global (2022),
sobretudo caps. 3, 5, 6, 9, 22, 24 e 25. Código didático; depende de numpy e scipy.

Convenções: taxas contínuas em decimal; prazos em anos; valores na ótica do banco.

Testes: python derivativos/codigo/test_derivativos.py
"""
from __future__ import annotations

import math

import numpy as np
from scipy.stats import norm

N = norm.cdf


# ---------------------------------------------------------------------------
# 1. Forwards e futuros (caps. 3 e 5)
#    Wiki: derivativos/conceitos/forwards-e-futuros.md, hedge-com-futuros.md
# ---------------------------------------------------------------------------

def forward_price(S0, r, T, q=0.0, income_pv=0.0, storage_pv=0.0):
    """F0 = (S0 − I + U)·e^{(r−q)T}: renda conhecida I, custo de estocagem U, yield q (dividendo ou juro externo)."""
    return (S0 - income_pv + storage_pv) * math.exp((r - q) * T)


def forward_value(F0, K, r, T):
    """Valor de um forward comprado com preço de entrega K: (F0 − K)·e^{−rT}."""
    return (F0 - K) * math.exp(-r * T)


def min_variance_hedge_ratio(sigma_spot, sigma_fut, rho):
    """h* = ρ·σ_S/σ_F: inclinação da regressão de ΔS em ΔF."""
    return rho * sigma_spot / sigma_fut


def hedge_contracts(h, exposure_units, contract_units):
    """Número ótimo de contratos N* = h*·Q_A/Q_F."""
    return h * exposure_units / contract_units


def beta_hedge_contracts(beta, portfolio_value, futures_price, multiplier, target_beta=0.0):
    """Contratos de índice para levar o beta da carteira de β para β*: (β* − β)·P/A (negativo = vender)."""
    return (target_beta - beta) * portfolio_value / (futures_price * multiplier)


def futures_convexity_adjustment(futures_rate, sigma, t1, t2):
    """Ho-Lee: taxa forward = taxa do futuro − ½σ²·t1·t2 (cap. 6)."""
    return futures_rate - 0.5 * sigma ** 2 * t1 * t2


# ---------------------------------------------------------------------------
# 2. VaR e expected shortfall (cap. 22)
#    Wiki: derivativos/conceitos/var-e-expected-shortfall.md
# ---------------------------------------------------------------------------

def var_es_historical(pnl, level=0.99):
    """VaR e ES por simulação histórica a partir de uma amostra de P&L (perdas positivas no resultado)."""
    losses = -np.asarray(pnl, float)
    var = float(np.quantile(losses, level))
    es = float(losses[losses >= var].mean())
    return var, es


def var_es_normal(sigma, level=0.99, mu=0.0):
    """VaR e ES paramétricos (normal) de uma perda com média −mu e desvio sigma."""
    z = norm.ppf(level)
    return -mu + sigma * z, -mu + sigma * norm.pdf(z) / (1 - level)


# ---------------------------------------------------------------------------
# 3. Probabilidades de default e CDS (caps. 24 e 25)
#    Wiki: derivativos/conceitos/risco-de-credito.md, derivativos/trades/cds.md
# ---------------------------------------------------------------------------

def hazard_from_spread(spread, recovery):
    """λ ≈ s/(1 − R) (eq. 24.2)."""
    return spread / (1 - recovery)


def interval_default_probs(times, spreads, recovery):
    """q_i = e^{−s(t_{i−1})t_{i−1}/(1−R)} − e^{−s(t_i)t_i/(1−R)}: probabilidade (neutra ao risco) de default em cada intervalo."""
    t = np.concatenate([[0.0], np.asarray(times, float)])
    s = np.concatenate([[0.0], np.asarray(spreads, float)])
    surv = np.exp(-s * t / (1 - recovery))
    return surv[:-1] - surv[1:]


def cds_par_spread(hazard, recovery, r, T, freq=4):
    """Spread par de um CDS com intensidade constante: PV(proteção) / PV(anuidade de prêmio)."""
    dt = 1 / freq
    times = np.arange(1, int(round(T * freq)) + 1) * dt
    surv = np.exp(-hazard * times)
    surv_prev = np.exp(-hazard * (times - dt))
    df = np.exp(-r * times)
    df_mid = np.exp(-r * (times - dt / 2))
    premium = np.sum(df * surv * dt) + np.sum(df_mid * (surv_prev - surv) * dt / 2)   # inclui accrued no default
    protection = (1 - recovery) * np.sum(df_mid * (surv_prev - surv))
    return protection / premium


# ---------------------------------------------------------------------------
# 4. Exposição de contraparte (cap. 24.7)
#    Wiki: derivativos/xva/exposicao-e-netting.md
# ---------------------------------------------------------------------------

def netted_exposure(values):
    """Com netting, a exposição é max(Σ V_i, 0); sem netting, Σ max(V_i, 0)."""
    v = np.asarray(values, float)
    return float(max(v.sum(), 0.0)), float(np.maximum(v, 0.0).sum())


def collateralized_exposure(v_t, v_lag):
    """Exposição do banco com CSA bilateral de threshold zero e período de margem de risco (cure period).

    v_t: valor do portfólio para o banco no default; v_lag: valor c dias antes (último colateral trocado).
    Se v_lag > 0, o banco tem colateral v_lag; se v_lag < 0, o banco postou |v_lag| e não recebe de volta.
    Exposição = max(v_t − C, 0), onde C = v_lag é o colateral líquido (positivo = recebido).
    Reproduz os quatro casos do Hull (seção 24.7).
    """
    out = np.maximum(np.asarray(v_t, float) - np.asarray(v_lag, float), 0.0)
    return float(out) if out.ndim == 0 else out


def simulate_forward_mtm(F0, K, sigma, r, T, times, paths=20000, seed=0):
    """Simula o valor de um forward comprado (entrega em T) nas datas `times`, sob a medida neutra ao risco."""
    rng = np.random.default_rng(seed)
    times = np.asarray(times, float)
    dt = np.diff(np.concatenate([[0.0], times]))
    z = rng.standard_normal((paths, len(times)))
    logF = np.log(F0) + np.cumsum(-0.5 * sigma ** 2 * dt + sigma * np.sqrt(dt) * z, axis=1)
    return (np.exp(logF) - K) * np.exp(-r * (T - times))


def exposure_profile(mtm, quantile=0.975):
    """Perfis de exposição: EE (esperada positiva), ENE (esperada negativa) e PFE (percentil alto)."""
    pos = np.maximum(mtm, 0.0)
    neg = np.minimum(mtm, 0.0)
    return pos.mean(axis=0), neg.mean(axis=0), np.quantile(pos, quantile, axis=0)


# ---------------------------------------------------------------------------
# 5. CVA e DVA (caps. 9 e 24)
#    Wiki: derivativos/xva/cva.md, dva.md
# ---------------------------------------------------------------------------

def cva_discrete(q, v):
    """CVA = Σ q_i v_i: q_i probabilidade de default no intervalo i; v_i VP da perda esperada no meio do intervalo."""
    return float(np.dot(q, v))


def cva_from_profile(ee_discounted, default_probs, recovery):
    """CVA = (1 − R)·Σ EE*(t_i)·q_i, com EE* já descontada (exposição esperada positiva)."""
    return float((1 - recovery) * np.dot(ee_discounted, default_probs))


def forward_expected_exposure_pv(F0, K, sigma, r, T, t):
    """VP da exposição esperada de um forward comprado sem colateral, exposto em t (Hull 24.7):
    e^{−rT}[F0 N(d1) − K N(d2)], com d1,2 = [ln(F0/K) ± σ²t/2]/(σ√t)."""
    sd = sigma * math.sqrt(t)
    d1 = (math.log(F0 / K) + 0.5 * sd * sd) / sd
    return math.exp(-r * T) * (F0 * N(d1) - K * N(d1 - sd))


def cva_single_payoff(f_nd, spread, T):
    """Derivativo único sem colateral pagando ao banco em T (ex.: opção comprada): f = f_nd·e^{−s·T} (Hull 24.7)."""
    return f_nd * (1 - math.exp(-spread * T))


# ---------------------------------------------------------------------------
# 6. FVA, MVA e KVA (cap. 9)
#    Wiki: derivativos/xva/fva.md, mva.md, kva.md
# ---------------------------------------------------------------------------

def _integrate(profile, times, rate_spread, discount, survival):
    dt = np.diff(np.concatenate([[0.0], np.asarray(times, float)]))
    return float(np.sum(rate_spread * np.asarray(profile) * discount * survival * dt))


def fva(ee, ene, times, funding_spread, r, survival=None, benefit_spread=None):
    """FVA = FCA − FBA.

    FCA = Σ s_f·EE(t)·D(t)·S(t)·Δt   (custo de financiar exposição positiva não colateralizada)
    FBA = Σ s_b·|ENE(t)|·D(t)·S(t)·Δt (benefício de exposição negativa)
    Na visão de Hull & White, o spread relevante é o MARGINAL (≈ liquidez), não o custo médio de captação.
    """
    times = np.asarray(times, float)
    D = np.exp(-r * times)
    S = np.ones_like(times) if survival is None else np.asarray(survival)
    sb = funding_spread if benefit_spread is None else benefit_spread
    fca = _integrate(ee, times, funding_spread, D, S)
    fba = _integrate(np.abs(ene), times, sb, D, S)
    return fca - fba, fca, fba


def initial_margin_proxy(mtm_sensitivity, sigma_daily, mpor_days=10, level=0.99):
    """Margem inicial ~ VaR de 99% em 10 dias de uma posição linear (proxy do tipo SIMM/CCP)."""
    return norm.ppf(level) * abs(mtm_sensitivity) * sigma_daily * math.sqrt(mpor_days)


def mva(expected_im, times, funding_spread, im_remuneration_spread, r, survival=None):
    """MVA = Σ (s_f − s_IM)·E[IM(t)]·D(t)·S(t)·Δt: custo de financiar a margem inicial acima do que ela rende."""
    times = np.asarray(times, float)
    D = np.exp(-r * times)
    S = np.ones_like(times) if survival is None else np.asarray(survival)
    return _integrate(expected_im, times, funding_spread - im_remuneration_spread, D, S)


def sa_ccr_ead(replacement_cost, pfe_addon, alpha=1.4):
    """EAD no SA-CCR (Basileia): α·(RC + PFE), com α = 1,4."""
    return alpha * (replacement_cost + pfe_addon)


def kva(expected_capital, times, hurdle, r, survival=None):
    """KVA = Σ h·E[K(t)]·D(t)·S(t)·Δt: custo do capital regulatório incremental à taxa de retorno exigida h."""
    times = np.asarray(times, float)
    D = np.exp(-r * times)
    S = np.ones_like(times) if survival is None else np.asarray(survival)
    return _integrate(expected_capital, times, hurdle, D, S)


def xva_total(f_nd, cva=0.0, dva=0.0, fva=0.0, mva=0.0, kva=0.0):
    """Valor ajustado: f_nd − CVA + DVA − FVA − MVA − KVA."""
    return f_nd - cva + dva - fva - mva - kva
