"""Probabilidade e estatística para trading (seção estatistica da wiki).

Implementa as ferramentas de Ross, *Introduction to Probability and Statistics for
Engineers and Scientists* (4ª ed.), com as extensões usadas em séries financeiras
(Newey-West, bootstrap em blocos, tamanho de amostra para Sharpe). Os testes em
test_estatistica.py reproduzem exemplos numéricos do livro.
"""
from __future__ import annotations

import math
from itertools import combinations

import numpy as np
from scipy import stats


# ---------------------------------------------------------------- descritiva e probabilidade
def chebyshev_min_fraction(k: float) -> float:
    """Fração mínima dos dados a menos de k desvios da média (qualquer distribuição)."""
    return 1 - 1 / k**2


def one_sided_chebyshev_max_fraction(k: float) -> float:
    """Fração máxima acima de média + k·s (desigualdade unilateral): 1/(1+k²)."""
    return 1 / (1 + k**2)


def bayes_posterior(prior: float, p_pos_given_true: float, p_pos_given_false: float) -> float:
    """P(hipótese | sinal positivo) pela fórmula de Bayes."""
    num = p_pos_given_true * prior
    return num / (num + p_pos_given_false * (1 - prior))


def var_of_sum(sigmas, corr) -> float:
    """Variância de uma soma: Σσ² + 2ΣΣ ρσσ (base da diversificação)."""
    s = np.asarray(sigmas, float)
    c = np.asarray(corr, float)
    return float(s @ c @ s)


# ---------------------------------------------------------------- distribuições
def binom_pmf_table(n: int, p: float):
    """Probabilidades binomiais pela recursão P{i+1} = (n−i)/(i+1)·p/(1−p)·P{i}."""
    out = [(1 - p) ** n]
    for i in range(n):
        out.append(out[-1] * (n - i) / (i + 1) * p / (1 - p))
    return np.array(out)


def clt_prob_sum_exceeds(n: int, mean: float, sd: float, threshold: float) -> tuple[float, float]:
    """P(soma de n v.a. IID > threshold) pelo teorema central do limite. Devolve (z, prob)."""
    z = (threshold - n * mean) / (sd * math.sqrt(n))
    return z, float(stats.norm.sf(z))


# ---------------------------------------------------------------- estimação
def z_interval(x, sigma: float, conf: float = 0.95, side: str = "two"):
    """Intervalo para a média com σ conhecido. side: 'two', 'lower' (x̄−z·σ/√n, ∞) ou 'upper'."""
    x = np.asarray(x, float)
    m, se = x.mean(), sigma / math.sqrt(x.size)
    if side == "two":
        z = stats.norm.ppf(1 - (1 - conf) / 2)
        return m - z * se, m + z * se
    z = stats.norm.ppf(conf)
    return (m - z * se, math.inf) if side == "lower" else (-math.inf, m + z * se)


def t_interval(x, conf: float = 0.95):
    """Intervalo t para a média com σ desconhecido."""
    x = np.asarray(x, float)
    n = x.size
    t = stats.t.ppf(1 - (1 - conf) / 2, n - 1)
    se = x.std(ddof=1) / math.sqrt(n)
    return x.mean() - t * se, x.mean() + t * se


def newey_west_se(x, lags: int | None = None) -> float:
    """Erro-padrão da média robusto a autocorrelação (Newey-West, núcleo de Bartlett)."""
    x = np.asarray(x, float) - np.mean(x)
    n = x.size
    if lags is None:
        lags = int(math.floor(4 * (n / 100) ** (2 / 9)))
    lrv = x @ x / n
    for k in range(1, lags + 1):
        w = 1 - k / (lags + 1)
        lrv += 2 * w * (x[k:] @ x[:-k]) / n
    return math.sqrt(lrv / n)


def mle_normal(x):
    """EMV da normal: (média, desvio com divisor n)."""
    x = np.asarray(x, float)
    return float(x.mean()), float(x.std(ddof=0))


def mle_poisson(x) -> float:
    """EMV de Poisson: a média amostral."""
    return float(np.mean(x))


# ---------------------------------------------------------------- testes
def z_test(xbar: float, mu0: float, sigma: float, n: int, alternative: str = "two-sided"):
    """Teste z para a média. Devolve (estatística, p-valor)."""
    z = math.sqrt(n) * (xbar - mu0) / sigma
    if alternative == "two-sided":
        return z, float(2 * stats.norm.sf(abs(z)))
    if alternative == "less":
        return z, float(stats.norm.cdf(z))
    return z, float(stats.norm.sf(z))


def z_test_power(mu0: float, mu1: float, sigma: float, n: int, alpha: float = 0.05) -> float:
    """Poder do teste z bilateral quando a média verdadeira é mu1."""
    za = stats.norm.ppf(1 - alpha / 2)
    d = math.sqrt(n) * (mu1 - mu0) / sigma
    return float(stats.norm.cdf(d - za) + stats.norm.cdf(-d - za))


def sample_size_for_mean(delta: float, sigma: float, alpha: float = 0.05, power: float = 0.8,
                         two_sided: bool = True) -> int:
    """n necessário para detectar uma diferença delta na média: ((z_α + z_β)σ/δ)²."""
    za = stats.norm.ppf(1 - alpha / 2) if two_sided else stats.norm.ppf(1 - alpha)
    zb = stats.norm.ppf(power)
    return math.ceil(((za + zb) * sigma / delta) ** 2)


def years_to_detect_sharpe(sharpe_annual: float, alpha: float = 0.05, power: float = 0.8) -> float:
    """Anos de dados para distinguir um Sharpe anual de zero (teste unilateral, retornos IID)."""
    za, zb = stats.norm.ppf(1 - alpha), stats.norm.ppf(power)
    return ((za + zb) / sharpe_annual) ** 2


def chi2_goodness_of_fit(observed, probs=None):
    """Teste qui-quadrado de aderência. Devolve (T, p-valor)."""
    o = np.asarray(observed, float)
    p = np.full(o.size, 1 / o.size) if probs is None else np.asarray(probs, float)
    e = o.sum() * p
    t = float(np.sum((o - e) ** 2 / e))
    return t, float(stats.chi2.sf(t, o.size - 1))


def runs_pmf(n: int, m: int, r: int) -> float:
    """P(R = r) para n uns e m zeros em ordem aleatória (Ross, eq. 12.5.1)."""
    total = math.comb(n + m, n)
    if r % 2 == 0:
        k = r // 2
        return 2 * math.comb(n - 1, k - 1) * math.comb(m - 1, k - 1) / total
    k = (r - 1) // 2
    return (math.comb(n - 1, k - 1) * math.comb(m - 1, k) + math.comb(n - 1, k) * math.comb(m - 1, k - 1)) / total


def runs_test(sequence) -> tuple[int, float]:
    """Teste de sequências (runs) para aleatoriedade de uma série binária. (runs, p-valor bilateral)."""
    s = np.asarray(sequence).astype(int)
    n, m = int(s.sum()), int(s.size - s.sum())
    r = int(1 + np.sum(s[1:] != s[:-1]))
    rmax = 2 * min(n, m) + (1 if n != m else 0)
    le = sum(runs_pmf(n, m, k) for k in range(2, r + 1))
    ge = sum(runs_pmf(n, m, k) for k in range(r, rmax + 1))
    return r, float(min(1.0, 2 * min(le, ge)))


def sign_test(x, m0: float = 0.0) -> float:
    """Teste do sinal para a mediana = m0 (bilateral, binomial exata)."""
    x = np.asarray(x, float)
    x = x[x != m0]
    k = int(np.sum(x < m0))
    return float(min(1.0, 2 * min(stats.binom.cdf(k, x.size, 0.5), stats.binom.sf(k - 1, x.size, 0.5))))


def signed_rank_statistic(x, m0: float = 0.0) -> float:
    """Estatística T do teste de postos com sinal: soma dos postos dos |x−m0| com x < m0."""
    d = np.asarray(x, float) - m0
    ranks = stats.rankdata(np.abs(d))
    return float(ranks[d < 0].sum())


def permutation_test_mean_diff(x, y, n_perm: int = 10000, rng=None) -> float:
    """p-valor bilateral de permutação para a diferença de médias."""
    rng = np.random.default_rng(rng)
    x, y = np.asarray(x, float), np.asarray(y, float)
    obs = abs(x.mean() - y.mean())
    pool = np.concatenate([x, y])
    count = 0
    for _ in range(n_perm):
        rng.shuffle(pool)
        if abs(pool[: x.size].mean() - pool[x.size:].mean()) >= obs - 1e-12:
            count += 1
    return (count + 1) / (n_perm + 1)


def exact_permutation_test(x, y) -> float:
    """Versão exata (todas as divisões) para amostras pequenas."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    pool = np.concatenate([x, y])
    obs = abs(x.mean() - y.mean())
    total = hits = 0
    idx = range(pool.size)
    for comb in combinations(idx, x.size):
        mask = np.zeros(pool.size, bool)
        mask[list(comb)] = True
        total += 1
        hits += abs(pool[mask].mean() - pool[~mask].mean()) >= obs - 1e-12
    return hits / total


# ---------------------------------------------------------------- regressão
def ols(x, y):
    """Regressão linear simples com inferência (Ross, cap. 9).

    Devolve dict com a, b, SSR (soma dos quadrados dos resíduos), s² = SSR/(n−2),
    erro-padrão de b, t de b, R² e resíduos padronizados.
    """
    x, y = np.asarray(x, float), np.asarray(y, float)
    n = x.size
    sxx = np.sum((x - x.mean()) ** 2)
    sxy = np.sum((x - x.mean()) * (y - y.mean()))
    syy = np.sum((y - y.mean()) ** 2)
    b = sxy / sxx
    a = y.mean() - b * x.mean()
    resid = y - a - b * x
    ssr = float(resid @ resid)
    s2 = ssr / (n - 2)
    se_b = math.sqrt(s2 / sxx)
    return {"a": float(a), "b": float(b), "Sxx": float(sxx), "Sxy": float(sxy), "Syy": float(syy),
            "SSR": ssr, "se_b": se_b, "t_b": float(b / se_b), "r2": float(1 - ssr / syy),
            "std_resid": resid / math.sqrt(s2)}


def wls(x, y, w):
    """Mínimos quadrados ponderados (pesos ∝ 1/variância de cada observação)."""
    x, y, w = (np.asarray(v, float) for v in (x, y, w))
    X = np.column_stack([np.ones_like(x), x])
    W = np.diag(w)
    a, b = np.linalg.solve(X.T @ W @ X, X.T @ W @ y)
    return float(a), float(b)


def durbin_watson(resid) -> float:
    """Estatística de Durbin-Watson (≈ 2 sem autocorrelação de 1ª ordem)."""
    e = np.asarray(resid, float)
    return float(np.sum(np.diff(e) ** 2) / np.sum(e**2))


# ---------------------------------------------------------------- controle de qualidade
def ewma_chart(x, mu: float, sigma: float, alpha: float, k: float = 3.0):
    """Carta EWMA: W_t = αX_t + (1−α)W_{t−1}, W_0 = μ. Limites ±kσ√(α/(2−α)).

    Devolve (W, ucl, lcl, primeiro índice fora de controle ou None).
    """
    w = []
    prev = mu
    for xt in x:
        prev = alpha * xt + (1 - alpha) * prev
        w.append(prev)
    half = k * sigma * math.sqrt(alpha / (2 - alpha))
    w = np.array(w)
    out = np.nonzero((w > mu + half) | (w < mu - half))[0]
    return w, mu + half, mu - half, (int(out[0]) if out.size else None)


def cusum(x, mu: float, sigma: float, d: float = 0.5, h: float = 5.0):
    """CUSUM unilateral para alta: S_t = max(0, S_{t−1} + (X_t − μ − dσ)); alarme em S_t > hσ."""
    s = 0.0
    path = []
    alarm = None
    for t, xt in enumerate(x):
        s = max(0.0, s + (xt - mu - d * sigma))
        path.append(s)
        if alarm is None and s > h * sigma:
            alarm = t
    return np.array(path), alarm


def xbar_limits(mu: float, sigma: float, n: int, k: float = 3.0):
    """Limites da carta X̄ de Shewhart: μ ± kσ/√n."""
    return mu - k * sigma / math.sqrt(n), mu + k * sigma / math.sqrt(n)


# ---------------------------------------------------------------- simulação e bootstrap
def bootstrap_prob_within(x, h: float, n_boot: int = 100_000, rng=None) -> float:
    """Ross 15.3d: P(|X̄* − x̄| ≤ h) estimada por bootstrap."""
    rng = np.random.default_rng(rng)
    x = np.asarray(x, float)
    means = rng.choice(x, size=(n_boot, x.size), replace=True).mean(axis=1)
    return float(np.mean(np.abs(means - x.mean()) <= h))


def bootstrap_ci(x, stat=np.mean, n_boot: int = 10_000, conf: float = 0.95, rng=None):
    """Intervalo de percentis por bootstrap IID."""
    rng = np.random.default_rng(rng)
    x = np.asarray(x, float)
    reps = np.array([stat(rng.choice(x, x.size, replace=True)) for _ in range(n_boot)])
    lo, hi = np.quantile(reps, [(1 - conf) / 2, 1 - (1 - conf) / 2])
    return float(lo), float(hi)


def stationary_bootstrap_sample(x, mean_block: float, rng=None):
    """Uma reamostra do bootstrap estacionário (Politis-Romano): blocos de tamanho geométrico."""
    rng = np.random.default_rng(rng)
    x = np.asarray(x, float)
    n = x.size
    out = np.empty(n)
    i = rng.integers(n)
    for t in range(n):
        out[t] = x[i]
        i = rng.integers(n) if rng.random() < 1 / mean_block else (i + 1) % n
    return out


def mc_runs_needed(sd: float, half_width: float, conf: float = 0.95) -> int:
    """Número de simulações para a média ter meia-largura de IC ≤ half_width."""
    z = stats.norm.ppf(1 - (1 - conf) / 2)
    return math.ceil((z * sd / half_width) ** 2)
