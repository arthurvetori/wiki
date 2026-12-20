"""Testes de quant.py. Rode: python trading-quantitativo/codigo/test_quant.py"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import quant as q  # noqa: E402

RNG = np.random.default_rng(42)


def test_sharpe_e_drawdown():
    r = np.array([0.01, -0.005, 0.02, 0.0, 0.01])
    expected = r.mean() / r.std(ddof=1) * math.sqrt(252)
    assert abs(q.sharpe(r) - expected) < 1e-12
    # 100 -> 110 -> 88 -> 96.8: maior queda 20%
    assert abs(q.max_drawdown([0.10, -0.20, 0.10]) - 0.20) < 1e-12


def test_psr_no_proprio_sharpe_e_meio():
    r = RNG.normal(0.001, 0.01, 1000)
    sr = r.mean() / r.std(ddof=1)
    assert abs(q.probabilistic_sharpe(r, sr) - 0.5) < 1e-9
    assert q.probabilistic_sharpe(r, 0.0) > 0.5


def test_dsr_cai_com_numero_de_tentativas():
    r = RNG.normal(0.0008, 0.01, 1260)
    var_sr = 0.05**2 / 1  # dispersão dos Sharpes diários entre tentativas
    dsrs = [q.deflated_sharpe(r, n, var_sr) for n in (1, 10, 100, 1000)]
    assert all(a > b for a, b in zip(dsrs, dsrs[1:]))
    assert q.expected_max_sharpe(1000, 1.0) > q.expected_max_sharpe(10, 1.0) > 0


def test_lei_fundamental():
    assert abs(q.information_ratio_fundamental_law(0.05, 400) - 1.0) < 1e-12


def test_momentum_cross_section_soma_zero_e_compra_vencedor():
    t, n = 300, 20
    drift = np.linspace(-0.001, 0.001, n)
    prices = 100 * np.cumprod(1 + drift + RNG.normal(0, 0.002, (t, n)), axis=0)
    w = q.cross_sectional_momentum_weights(prices, quantile=0.1)
    assert abs(w.sum()) < 1e-12 and abs(np.abs(w).sum() - 2) < 1e-12
    assert w[-1] > 0 and w[0] < 0


def test_tsmom_sinal_e_tamanho():
    r = np.column_stack([RNG.normal(0.002, 0.01, 300), RNG.normal(-0.002, 0.02, 300)])
    pos = q.tsmom_positions(r)
    assert pos[0] > 0 and pos[1] < 0
    assert abs(pos[0]) > abs(pos[1])  # o ativo menos volátil recebe posição maior


def test_vol_target_tem_teto():
    calmo = RNG.normal(0, 0.001, 50)
    assert q.vol_target_weight(calmo, 0.10) == 3.0
    agitado = RNG.normal(0, 0.03, 50)
    assert q.vol_target_weight(agitado, 0.10) < 1


def test_kelly_maximiza_crescimento_e_dobro_zera():
    mu, sigma = 0.08, 0.20
    f = q.kelly_fraction(mu, sigma)
    assert abs(f - 2.0) < 1e-12
    g = q.log_growth(f, mu, sigma)
    assert g > q.log_growth(0.5 * f, mu, sigma) > 0
    assert abs(q.log_growth(2 * f, mu, sigma)) < 1e-12  # 2x Kelly: crescimento zero


def test_meia_vida_ou():
    theta, n = 0.05, 20000  # meia-vida teórica ln2/−ln(1−θ) ≈ 13,5
    x = np.zeros(n)
    for t in range(1, n):
        x[t] = x[t - 1] * (1 - theta) + RNG.normal(0, 1)
    hl = q.ou_half_life(x)
    assert abs(hl - math.log(2) / -math.log(1 - theta)) < 2.5
    assert q.ou_half_life(np.cumsum(RNG.normal(0, 1, 5000))) > 50  # passeio aleatório: lenta


def test_pares_cointegrados_lucram():
    n = 1500
    x = 50 + np.cumsum(RNG.normal(0, 1, n))
    e = np.zeros(n)
    for t in range(1, n):
        e[t] = 0.9 * e[t - 1] + RNG.normal(0, 1)
    y = 5 + 1.5 * x + e
    a, b = q.hedge_ratio(y, x)
    assert abs(b - 1.5) < 0.05
    pnl = q.pairs_backtest(y, x, formation=500)
    assert pnl.sum() > 0


def test_distance_pairs_acha_o_par():
    n = 250
    base = np.cumsum(RNG.normal(0, 1, n)) + 100
    p = np.column_stack([base, base + RNG.normal(0, 0.2, n), 100 + np.cumsum(RNG.normal(0, 1, n))])
    assert q.distance_pairs(p, top=1) == [(0, 1)]


def test_avellaneda_stoikov():
    bid0, ask0 = q.avellaneda_stoikov_quotes(100, 0, 0.1, 2.0, 1.0, 1.5)
    assert abs((bid0 + ask0) / 2 - 100) < 1e-12
    bid, ask = q.avellaneda_stoikov_quotes(100, 5, 0.1, 2.0, 1.0, 1.5)
    assert (bid + ask) / 2 < 100  # comprado: baixa as cotações para vender o estoque
    assert abs((ask - bid) - (ask0 - bid0)) < 1e-12


def test_almgren_chriss():
    twap = q.almgren_chriss_trajectory(1e6, 10, 1.0, 0.3, 1e-6, 0.0)
    assert np.allclose(np.diff(twap), -1e5)
    urgente = q.almgren_chriss_trajectory(1e6, 10, 1.0, 0.3, 1e-6, 1e-4)
    assert abs(urgente[0] - 1e6) < 1e-6 and abs(urgente[-1]) < 1e-6
    assert urgente[1] < twap[1]  # aversão a risco antecipa a venda


def test_raiz_quadrada():
    c1 = q.square_root_impact(1e5, 1e7, 0.02)
    c4 = q.square_root_impact(4e5, 1e7, 0.02)
    assert abs(c4 / c1 - 2) < 1e-12 and abs(c1 - 0.002) < 1e-12


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t()
        print("ok", t.__name__)
    print(f"{len(tests)} testes passaram")
