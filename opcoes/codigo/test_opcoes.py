"""Testes das implementações de opcoes.py. Rode: python opcoes/codigo/test_opcoes.py"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import opcoes as o  # noqa: E402

S, K, T, r, q, sig = 100.0, 100.0, 1.0, 0.05, 0.0, 0.20


def close(a, b, tol):
    assert abs(a - b) <= tol, f"{a} != {b} (tol {tol})"


def test_bs_valor_conhecido():
    # Valor de referência clássico (Hull): call ATM, 1 ano, r=5%, vol=20% -> 10.4506
    close(o.bs_price(S, K, T, r, q, sig, 1), 10.4506, 1e-4)


def test_paridade_put_call():
    for qq in (0.0, 0.03):
        c = o.bs_price(S, 95, T, r, qq, sig, 1)
        p = o.bs_price(S, 95, T, r, qq, sig, -1)
        close(c - p, S * math.exp(-qq * T) - 95 * math.exp(-r * T), 1e-10)


def test_black76_igual_bs_no_forward():
    F = S * math.exp((r - q) * T)
    close(o.black76_price(F, K, T, math.exp(-r * T), sig, 1), o.bs_price(S, K, T, r, q, sig, 1), 1e-10)


def test_gregas_contra_diferencas_finitas():
    h = 1e-4
    for cp in (1, -1):
        g = o.bs_greeks(S, 105, T, r, 0.02, sig, cp)
        f = lambda s=S, v=sig, t=T, rr=r: o.bs_price(s, 105, t, rr, 0.02, v, cp)
        close(g.delta, (f(s=S + h) - f(s=S - h)) / (2 * h), 1e-6)
        close(g.gamma, (f(s=S + h) - 2 * f() + f(s=S - h)) / h ** 2, 1e-4)
        close(g.vega, (f(v=sig + h) - f(v=sig - h)) / (2 * h), 1e-5)
        close(g.theta, -(f(t=T + h) - f(t=T - h)) / (2 * h), 1e-5)
        close(g.rho, (f(rr=r + h) - f(rr=r - h)) / (2 * h), 1e-5)
        vega = lambda s=S, v=sig: o.bs_greeks(s, 105, T, r, 0.02, v, cp).vega
        close(g.vanna, (vega(s=S + h) - vega(s=S - h)) / (2 * h), 1e-4)
        close(g.volga, (vega(v=sig + h) - vega(v=sig - h)) / (2 * h), 1e-3)


def test_vol_implicita_ida_e_volta():
    for k in (70, 100, 140):
        for cp in (1, -1):
            p = o.bs_price(S, k, 0.5, r, 0.01, 0.33, cp)
            close(o.implied_vol(p, S, k, 0.5, r, 0.01, cp), 0.33, 1e-8)


def test_vol_implicita_rejeita_arbitragem():
    try:
        o.implied_vol(200.0, S, K, T, r, q, 1)
    except ValueError:
        return
    raise AssertionError("deveria rejeitar preço acima do spot")


def test_binomial_converge_e_americana():
    eu = o.crr_price(S, K, T, r, q, sig, -1, steps=1000)
    close(eu, o.bs_price(S, K, T, r, q, sig, -1), 0.01)
    am = o.crr_price(S, K, T, r, q, sig, -1, steps=1000, american=True)
    assert am > eu + 0.2, "put americana deve valer mais que a europeia com r>0"
    # call americana sem dividendos = europeia
    close(o.crr_price(S, K, T, r, 0.0, sig, 1, 500, True), o.crr_price(S, K, T, r, 0.0, sig, 1, 500, False), 1e-9)


def _gbm_ohlc(sigma, days=5000, seed=3, sub=50):
    rng = np.random.default_rng(seed)
    dt = 1 / 252 / sub
    x = np.cumsum(sigma * math.sqrt(dt) * rng.standard_normal(days * sub))
    p = 100 * np.exp(np.concatenate([[0], x]))
    o_, h, l, c = [], [], [], []
    for d in range(days):
        seg = p[d * sub:(d + 1) * sub + 1]
        o_.append(seg[0]); h.append(seg.max()); l.append(seg.min()); c.append(seg[-1])
    return np.array(o_), np.array(h), np.array(l), np.array(c)


def test_estimadores_de_vol_historica():
    o_, h, l, c = _gbm_ohlc(0.25, days=2000, sub=500)
    close(o.vol_close_to_close(np.concatenate([[o_[0]], c])), 0.25, 0.012)
    # Com amostragem discreta intradiária, high-low subestima (o máximo verdadeiro não é observado)
    pk, gk = o.vol_parkinson(h, l), o.vol_garman_klass(o_, h, l, c)
    close(pk, 0.25, 0.02)
    close(gk, 0.25, 0.02)
    assert pk < 0.25 and gk < 0.25, "viés de amostragem discreta deve ser para baixo"
    close(o.vol_ewma(c, 0.97), 0.25, 0.08)


def test_estimadores_viés_cresce_com_menos_pontos():
    _, h1, l1, _ = _gbm_ohlc(0.25, days=1000, sub=20, seed=5)
    _, h2, l2, _ = _gbm_ohlc(0.25, days=1000, sub=400, seed=5)
    assert o.vol_parkinson(h1, l1) < o.vol_parkinson(h2, l2)


def test_garch_reverte_a_media():
    omega, a, b = 1e-6, 0.08, 0.90
    lr = omega / (1 - a - b)
    curto = o.garch11_forecast(omega, a, b, 4 * lr, 5)
    longo = o.garch11_forecast(omega, a, b, 4 * lr, 2000)
    assert curto > longo > lr


def test_vol_forward():
    close(o.forward_vol(0.20, 1.0, 0.20, 2.0), 0.20, 1e-12)
    close(o.forward_vol(0.20, 1.0, 0.25, 2.0), math.sqrt((0.0625 * 2 - 0.04) / 1), 1e-12)
    try:
        o.forward_vol(0.30, 1.0, 0.20, 2.0)
    except ValueError:
        return
    raise AssertionError("deveria acusar arbitragem de calendário")


def test_fx_delta_strike_ida_e_volta():
    args = dict(S=1.10, T=0.5, rd=0.04, rf=0.02, sigma=0.09)
    for spot in (False, True):
        for pa in (False, True):
            for cp, dlt in ((1, 0.25), (-1, -0.25), (1, 0.10), (-1, -0.10)):
                k = o.fx_strike_from_delta(dlt, cp=cp, spot=spot, premium_adjusted=pa, **args)
                close(o.fx_delta(args["S"], k, args["T"], args["rd"], args["rf"], args["sigma"], cp, spot, pa), dlt, 1e-9)


def test_atm_dns_tem_delta_zero():
    S0, T0, rd, rf, v = 1.10, 1.0, 0.04, 0.02, 0.10
    for pa in (False, True):
        k = o.fx_atm_dns_strike(S0, T0, rd, rf, v, pa)
        s = o.fx_delta(S0, k, T0, rd, rf, v, 1, False, pa) + o.fx_delta(S0, k, T0, rd, rf, v, -1, False, pa)
        close(s, 0.0, 1e-12)


def test_vanna_volga_reproduz_pilares():
    S0, T0, rd, rf = 1.10, 0.5, 0.04, 0.02
    atm, rr, bf = 0.09, -0.015, 0.004
    vc, vp = o.smile_from_quotes(atm, rr, bf)
    k25p = o.fx_strike_from_delta(-0.25, S0, T0, rd, rf, vp, -1)
    katm = o.fx_atm_dns_strike(S0, T0, rd, rf, atm)
    k25c = o.fx_strike_from_delta(0.25, S0, T0, rd, rf, vc, 1)
    ks, vs = [k25p, katm, k25c], [vp, atm, vc]
    for k, v in zip(ks, vs):
        close(o.vanna_volga_vol(k, S0, T0, rd, rf, ks, vs), v, 1e-8)
    # entre os pilares o smile é contínuo e fica entre os valores vizinhos
    mid = o.vanna_volga_vol(0.5 * (k25p + katm), S0, T0, rd, rf, ks, vs)
    assert min(vp, atm) - 1e-3 <= mid <= max(vp, atm) + 1e-3


def test_sabr_casos_limite():
    # beta=1, nu=0: lognormal puro, vol = alpha em qualquer strike
    for k in (0.8, 1.0, 1.3):
        close(o.sabr_vol(1.0, k, 1.0, 0.2, 1.0, 0.0, 0.0), 0.2, 1e-12)
    # rho negativo gera skew: vol maior em strikes baixos
    assert o.sabr_vol(1.0, 0.8, 1.0, 0.2, 1.0, -0.5, 0.6) > o.sabr_vol(1.0, 1.2, 1.0, 0.2, 1.0, -0.5, 0.6)
    # continuidade em torno do ATM
    close(o.sabr_vol(1.0, 1.0 + 1e-7, 1.0, 0.2, 0.5, -0.3, 0.4), o.sabr_vol(1.0, 1.0, 1.0, 0.2, 0.5, -0.3, 0.4), 1e-6)


def test_heston_limite_bs_e_paridade():
    # vol da vol ~0 e v0 = theta: Heston ~ Black-Scholes com vol sqrt(v0)
    h = o.heston_price(S, 110, T, r, q, kappa=2.0, theta=0.04, xi=1e-4, rho=0.0, v0=0.04)
    close(h, o.bs_price(S, 110, T, r, q, 0.2, 1), 1e-4)
    c = o.heston_price(S, 90, T, r, q, 1.5, 0.05, 0.6, -0.7, 0.04, 1)
    p = o.heston_price(S, 90, T, r, q, 1.5, 0.05, 0.6, -0.7, 0.04, -1)
    close(c - p, S - 90 * math.exp(-r * T), 1e-8)
    # rho negativo -> skew negativo de vol implícita
    iv = lambda k: o.implied_vol(o.heston_price(S, k, T, r, q, 1.5, 0.04, 0.6, -0.7, 0.04), S, k, T, r, q)
    assert iv(80) > iv(100) > iv(120)


def test_dupire_superficie_plana_e_termo():
    close(o.dupire_local_vol(lambda k, t: 0.2, S, 110, 1.0, r, q), 0.2, 1e-4)
    # sem smile, vol local = vol forward instantânea: iv^2 T = 0.04 T + 0.01 T^2 -> local^2 = 0.04 + 0.02 T
    iv = lambda k, t: math.sqrt(0.04 + 0.01 * t)
    close(o.dupire_local_vol(iv, S, 100, 1.0, r, q), math.sqrt(0.06), 1e-4)


def test_monte_carlo_converge():
    m, se = o.mc_european(S, K, T, r, q, sig, 1, 400_000)
    close(m, o.bs_price(S, K, T, r, q, sig, 1), 4 * se)


def test_hedge_ganha_a_diferenca_de_vol():
    # vendeu a 25% de vol implícita, realizou 15%: lucro esperado positivo
    lucro, _ = o.hedge_pnl_simulation(S, K, 0.25, 0.0, 0.25, 0.15, steps=100, paths=300)
    perda, _ = o.hedge_pnl_simulation(S, K, 0.25, 0.0, 0.15, 0.25, steps=100, paths=300)
    assert lucro > 0 > perda
    # magnitude ~ vega * (vol_impl - vol_real)
    vega = o.bs_greeks(S, K, 0.25, 0.0, 0.0, 0.20, 1).vega
    close(lucro, vega * 0.10, 0.6)


if __name__ == "__main__":
    fails = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            try:
                fn()
                print("ok  ", name)
            except Exception as e:  # noqa: BLE001
                fails += 1
                print("FALHA", name, "->", e)
    print("todos os testes passaram" if not fails else f"{fails} falha(s)")
    sys.exit(1 if fails else 0)
