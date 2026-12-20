"""Ferramentas de trading quantitativo da wiki (seção trading-quantitativo).

Implementações didáticas, vetorizadas com numpy, das ideias descritas nas páginas:
métricas de desempenho e de overfitting, sinais de momentum, reversão à média
(pares e Ornstein-Uhlenbeck), dimensionamento de posição, market making e execução.
Não são sistemas de produção: não tratam dados faltantes, custos reais nem calendário.
"""
from __future__ import annotations

import math

import numpy as np
from scipy.stats import norm

EULER_GAMMA = 0.5772156649015329


# ---------------------------------------------------------------- métricas
def sharpe(returns, periods_per_year: int = 252, rf: float = 0.0) -> float:
    """Sharpe anualizado de retornos por período (rf por período)."""
    r = np.asarray(returns, float) - rf
    sd = r.std(ddof=1)
    return float(r.mean() / sd * math.sqrt(periods_per_year)) if sd > 0 else float("nan")


def max_drawdown(returns) -> float:
    """Maior queda do pico ao vale da curva de capital (número positivo, fração)."""
    wealth = np.cumprod(1 + np.asarray(returns, float))
    peak = np.maximum.accumulate(np.concatenate([[1.0], wealth]))[1:]
    return float(np.max(1 - wealth / peak))


def probabilistic_sharpe(returns, sr_benchmark: float = 0.0) -> float:
    """PSR (Bailey e López de Prado): P(SR verdadeiro > sr_benchmark).

    Sharpes **por período** (não anualizados). Corrige pela assimetria e curtose.
    """
    r = np.asarray(returns, float)
    t = r.size
    sr = r.mean() / r.std(ddof=1)
    z = (r - r.mean()) / r.std(ddof=0)
    skew = float(np.mean(z**3))
    kurt = float(np.mean(z**4))  # curtose total (normal = 3)
    denom = math.sqrt(max(1 - skew * sr + (kurt - 1) / 4 * sr**2, 1e-12))
    return float(norm.cdf((sr - sr_benchmark) * math.sqrt(t - 1) / denom))


def expected_max_sharpe(n_trials: int, var_sharpe: float) -> float:
    """Sharpe máximo esperado entre n_trials estratégias sem habilidade (SR verdadeiro 0)."""
    if n_trials < 2:
        return 0.0
    a = norm.ppf(1 - 1 / n_trials)
    b = norm.ppf(1 - 1 / (n_trials * math.e))
    return math.sqrt(var_sharpe) * ((1 - EULER_GAMMA) * a + EULER_GAMMA * b)


def deflated_sharpe(returns, n_trials: int, var_sharpe: float) -> float:
    """DSR: PSR contra o Sharpe máximo esperado por acaso após n_trials tentativas.

    var_sharpe é a variância dos Sharpes (por período) das tentativas feitas.
    """
    return probabilistic_sharpe(returns, expected_max_sharpe(n_trials, var_sharpe))


def information_ratio_fundamental_law(ic: float, breadth: float) -> float:
    """Lei fundamental de Grinold: IR ≈ IC · √breadth."""
    return ic * math.sqrt(breadth)


# ---------------------------------------------------------------- sinais
def cross_sectional_momentum_weights(prices, lookback: int = 252, skip: int = 21, quantile: float = 0.1):
    """Pesos long-short de momentum 12-1 (Jegadeesh-Titman) na última data.

    prices: matriz (T, N). Compra o decil vencedor e vende o perdedor, pesos iguais,
    soma zero e exposição bruta 2.
    """
    p = np.asarray(prices, float)
    ret = p[-1 - skip] / p[-1 - lookback] - 1
    n = ret.size
    k = max(1, int(round(n * quantile)))
    order = np.argsort(ret)
    w = np.zeros(n)
    w[order[-k:]] = 1 / k
    w[order[:k]] = -1 / k
    return w


def tsmom_positions(returns, lookback: int = 252, vol_window: int = 60, target_vol: float = 0.40,
                    periods_per_year: int = 252):
    """Posições de time-series momentum (Moskowitz-Ooi-Pedersen) na última data.

    returns: matriz (T, N). Sinal = sinal do retorno acumulado em `lookback`;
    tamanho = vol-alvo / vol ex-ante de cada ativo (MOP usam 40% por ativo).
    """
    r = np.asarray(returns, float)
    signal = np.sign(np.prod(1 + r[-lookback:], axis=0) - 1)
    vol = r[-vol_window:].std(axis=0, ddof=1) * math.sqrt(periods_per_year)
    return signal * target_vol / vol


def vol_target_weight(returns, target_vol: float, window: int = 21, periods_per_year: int = 252,
                      max_leverage: float = 3.0) -> float:
    """Peso de volatility targeting (Moreira-Muir, Barroso-Santa-Clara), com teto."""
    r = np.asarray(returns, float)[-window:]
    vol = r.std(ddof=1) * math.sqrt(periods_per_year)
    return float(min(target_vol / vol, max_leverage))


def kelly_fraction(mu: float, sigma: float, rf: float = 0.0) -> float:
    """Fração de Kelly contínua: f* = (μ − r)/σ²."""
    return (mu - rf) / sigma**2


def log_growth(f: float, mu: float, sigma: float, rf: float = 0.0) -> float:
    """Crescimento logarítmico esperado com alavancagem f: r + f(μ−r) − f²σ²/2."""
    return rf + f * (mu - rf) - 0.5 * f**2 * sigma**2


# ---------------------------------------------------------------- reversão à média
def ou_half_life(x) -> float:
    """Meia-vida da reversão: regride Δx em x_{t-1}; meia-vida = ln2 / −ln(1+b)."""
    x = np.asarray(x, float)
    dx = np.diff(x)
    X = np.column_stack([np.ones(x.size - 1), x[:-1]])
    _, b = np.linalg.lstsq(X, dx, rcond=None)[0]
    if b >= 0:
        return float("inf")
    return float(math.log(2) / -math.log(1 + b))


def hedge_ratio(y, x) -> tuple[float, float]:
    """Regressão de Engle-Granger y = a + βx; devolve (a, β)."""
    X = np.column_stack([np.ones(len(x)), np.asarray(x, float)])
    a, b = np.linalg.lstsq(X, np.asarray(y, float), rcond=None)[0]
    return float(a), float(b)


def zscore(series, window: int | None = None):
    """Z-score da série (janela móvel se window for dado)."""
    s = np.asarray(series, float)
    if window is None:
        return (s - s.mean()) / s.std(ddof=1)
    out = np.full(s.size, np.nan)
    for t in range(window, s.size + 1):
        w = s[t - window:t]
        out[t - 1] = (s[t - 1] - w.mean()) / w.std(ddof=1)
    return out


def pairs_backtest(y, x, formation: int, entry: float = 2.0, exit: float = 0.0, stop: float | None = 4.0):
    """Backtest simples de pares: β e estatísticas do spread estimados na formação.

    Abre vendido no spread quando z > entry e comprado quando z < −entry; fecha ao cruzar
    `exit` ou no `stop`. Devolve o P&L diário (em unidades do spread) do período de teste.
    """
    y = np.asarray(y, float)
    x = np.asarray(x, float)
    a, b = hedge_ratio(y[:formation], x[:formation])
    spread = y - a - b * x
    mu, sd = spread[:formation].mean(), spread[:formation].std(ddof=1)
    z = (spread - mu) / sd
    pos = 0
    pnl = []
    for t in range(formation, len(y) - 1):
        if pos == 0:
            if z[t] > entry:
                pos = -1
            elif z[t] < -entry:
                pos = 1
        else:
            crossed = (pos == -1 and z[t] <= exit) or (pos == 1 and z[t] >= -exit)
            stopped = stop is not None and abs(z[t]) >= stop
            if crossed or stopped:
                pos = 0
        pnl.append(pos * (spread[t + 1] - spread[t]))
    return np.array(pnl)


def distance_pairs(prices, top: int = 5):
    """Seleção de pares de Gatev et al.: menor soma de quadrados entre preços normalizados."""
    p = np.asarray(prices, float)
    norm_p = p / p[0]
    n = p.shape[1]
    scores = []
    for i in range(n):
        for j in range(i + 1, n):
            scores.append((float(np.sum((norm_p[:, i] - norm_p[:, j]) ** 2)), i, j))
    scores.sort()
    return [(i, j) for _, i, j in scores[:top]]


# ---------------------------------------------------------------- microestrutura
def avellaneda_stoikov_quotes(mid: float, inventory: float, gamma: float, sigma: float,
                              time_left: float, k: float) -> tuple[float, float]:
    """Cotações (bid, ask) do modelo de Avellaneda-Stoikov (2008).

    Preço de reserva r = s − qγσ²(T−t); spread total = γσ²(T−t) + (2/γ)ln(1+γ/k).
    """
    reservation = mid - inventory * gamma * sigma**2 * time_left
    spread = gamma * sigma**2 * time_left + (2 / gamma) * math.log(1 + gamma / k)
    return reservation - spread / 2, reservation + spread / 2


def almgren_chriss_trajectory(shares: float, n_steps: int, horizon: float, sigma: float,
                              eta: float, risk_aversion: float):
    """Estoque a liquidar em cada instante (Almgren-Chriss, impacto temporário linear η).

    x_j = X·sinh(κ(T−t_j))/sinh(κT), com cosh(κτ) = 1 + λσ²τ²/(2η). λ→0 dá TWAP.
    """
    tau = horizon / n_steps
    t = np.linspace(0, horizon, n_steps + 1)
    if risk_aversion <= 0:
        return shares * (1 - t / horizon)
    kappa = math.acosh(1 + risk_aversion * sigma**2 * tau**2 / (2 * eta)) / tau
    return shares * np.sinh(kappa * (horizon - t)) / math.sinh(kappa * horizon)


def square_root_impact(order_size: float, daily_volume: float, daily_vol: float, y: float = 1.0) -> float:
    """Impacto de mercado pela lei da raiz quadrada: custo ≈ Y·σ_diária·√(Q/V) (fração do preço)."""
    return y * daily_vol * math.sqrt(order_size / daily_volume)
