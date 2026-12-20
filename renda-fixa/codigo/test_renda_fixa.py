"""Testes de renda_fixa.py. Rode: python renda-fixa/codigo/test_renda_fixa.py"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import renda_fixa as rf  # noqa: E402


def close(a, b, tol):
    assert abs(a - b) <= tol, f"{a} != {b} (tol {tol})"


def test_titulo_ao_par_e_yield():
    close(rf.bond_price(0.06, 10, 0.06, 2), 100.0, 1e-10)
    p = rf.bond_price(0.05, 7, 0.063, 2)
    close(rf.bond_yield(p, 0.05, 7, 2), 0.063, 1e-12)
    assert rf.bond_price(0.05, 7, 0.07, 1) < 100 < rf.bond_price(0.05, 7, 0.03, 1)


def test_duration_convexidade():
    # zero-cupom: Macaulay = prazo
    r = rf.bond_risk(0.0, 5, 0.04, 1)
    close(r["macaulay"], 5.0, 1e-12)
    # $duration e convexidade contra diferenças finitas
    c, T, y, f, h = 0.05, 10, 0.045, 2, 1e-5
    r = rf.bond_risk(c, T, y, f)
    pu, p0, pd = rf.bond_price(c, T, y + h, f), rf.bond_price(c, T, y, f), rf.bond_price(c, T, y - h, f)
    close(r["dollar_duration"], (pd - pu) / (2 * h), 1e-4)
    close(r["convexity"], (pu + pd - 2 * p0) / (p0 * h * h), 1e-2)
    close(r["dv01"], r["dollar_duration"] * 1e-4, 1e-15)
    # com convexidade a aproximação de 2ª ordem é bem melhor para choques grandes
    dy = 0.02
    real = rf.bond_price(c, T, y + dy, f) / p0 - 1
    erro1 = abs(real - rf.price_change_approx(r["modified"], 0, dy))
    erro2 = abs(real - rf.price_change_approx(r["modified"], r["convexity"], dy))
    assert erro2 < erro1 / 5


def test_teoremas_de_preco():
    # prazo maior e cupom menor -> mais sensibilidade
    assert rf.bond_risk(0.05, 20, 0.05)["modified"] > rf.bond_risk(0.05, 5, 0.05)["modified"]
    assert rf.bond_risk(0.02, 10, 0.05)["modified"] > rf.bond_risk(0.08, 10, 0.05)["modified"]


def test_hedge_por_duration():
    a = rf.bond_risk(0.04, 10, 0.05)
    h = rf.bond_risk(0.05, 5, 0.05)
    q = rf.duration_hedge_ratio(a["dollar_duration"], h["dollar_duration"])
    close(a["dollar_duration"] + q * h["dollar_duration"], 0.0, 1e-9)
    assert q < 0


def test_bootstrap_recupera_curva():
    z = lambda t: 0.03 + 0.004 * t - 0.0002 * t * t
    coupons = [0.03, 0.035, 0.04, 0.045, 0.05]
    prices = [sum(100 * c * math.exp(-z(k) * k) for k in range(1, n + 1)) + 100 * math.exp(-z(n) * n)
              for n, c in enumerate(coupons, start=1)]
    dfs = rf.bootstrap_annual(coupons, prices)
    for n, d in enumerate(dfs, start=1):
        close(d, math.exp(-z(n) * n), 1e-12)


def test_nelson_siegel_ajuste():
    true = (0.05, -0.02, 0.015, 1.8)
    mats = np.array([0.5, 1, 2, 3, 5, 7, 10, 15, 20, 30])
    rng = np.random.default_rng(0)
    obs = rf.nelson_siegel(mats, *true) + rng.normal(0, 2e-5, len(mats))
    fit = rf.fit_nelson_siegel(mats, obs)
    close(float(np.max(np.abs(rf.nelson_siegel(mats, *fit) - obs))), 0.0, 1e-4)
    close(fit[0], 0.05, 2e-3)  # b0 = taxa longa
    # limites: t->0 dá b0+b1; Svensson com b3=0 = Nelson-Siegel
    close(float(rf.nelson_siegel(1e-8, *true)), true[0] + true[1], 1e-6)
    close(float(rf.svensson(5, 0.05, -0.02, 0.015, 0.0, 1.8, 5)), float(rf.nelson_siegel(5, *true)), 1e-14)


def test_forward_e_par():
    close(rf.forward_rate(0.03, 1, 0.04, 2), 0.05, 1e-14)
    dfs = [math.exp(-0.04 * t) for t in range(1, 6)]
    c = rf.par_yield(dfs)
    close(sum(100 * c * d for d in dfs) + 100 * dfs[-1], 100.0, 1e-10)


def test_pca_acha_nivel():
    rng = np.random.default_rng(1)
    mats = np.array([1, 2, 5, 10, 30])
    lvl = rng.normal(0, 0.06, 2000)[:, None] * np.ones(5)
    slope = rng.normal(0, 0.02, 2000)[:, None] * (mats / 30 - 0.5)
    X = lvl + slope + rng.normal(0, 0.003, (2000, 5))
    ev, vecs = rf.pca_curve(X)
    assert ev[0] > 0.85 and ev[0] + ev[1] > 0.97
    assert np.all(vecs[:, 0] > 0)                     # 1º fator: todos andam juntos


def test_fatores_ns_e_butterfly():
    params = (0.05, -0.02, 0.01, 2.0)
    d = rf.ns_factor_durations(0.05, 10, params)
    assert d[0] > d[1] > 0                            # nível pesa mais que inclinação num título de 10a
    s, m, l = rf.bond_risk(0.03, 2, 0.05), rf.bond_risk(0.05, 5, 0.05), rf.bond_risk(0.06, 10, 0.05)
    qs, ql = rf.butterfly_weights(s["price"], s["dollar_duration"], m["price"], m["dollar_duration"],
                                  l["price"], l["dollar_duration"], q_m=-1.0)
    close(qs * s["price"] - m["price"] + ql * l["price"], 0.0, 1e-9)
    close(qs * s["dollar_duration"] - m["dollar_duration"] + ql * l["dollar_duration"], 0.0, 1e-9)
    # barbell (asas) é mais convexo que o bullet (miolo) de mesma $duration e custo
    conv_wings = qs * s["price"] * s["convexity"] + ql * l["price"] * l["convexity"]
    assert conv_wings > m["price"] * m["convexity"]


def test_swap():
    dfs = [math.exp(-0.03 * t * 0.5) for t in range(1, 21)]
    acc = [0.5] * 20
    k = rf.swap_rate(dfs, acc)
    close(rf.swap_value_payer(k, dfs, acc), 0.0, 1e-14)
    assert rf.swap_value_payer(k - 0.01, dfs, acc) > 0


def test_futuros_ctd():
    cf = rf.conversion_factor(0.06, 10.3)
    close(cf, 1.0, 1e-12)                           # cupom = cupom nocional -> CF = 1
    assert rf.conversion_factor(0.08, 10) > 1 > rf.conversion_factor(0.04, 10)
    bonds = [dict(clean=101.0, cf=1.02), dict(clean=96.0, cf=0.97), dict(clean=110.0, cf=1.12)]
    i, g = rf.cheapest_to_deliver(98.0, bonds)
    assert i == int(np.argmax(g))
    assert rf.implied_repo(100, 1, 101.5, 1.0, 1.5, 90) > 0


def test_vasicek_cir():
    # sigma -> 0 e r0 = b: zero-cupom = e^{-bT}
    close(rf.vasicek_zcb(0.04, 0.5, 0.04, 1e-8, 5), math.exp(-0.2), 1e-9)
    close(rf.cir_zcb(0.04, 0.5, 0.04, 2e-3, 5), math.exp(-0.2), 1e-5)
    # CIR e Vasicek com a mesma variância local em r0 dão preços próximos
    close(rf.cir_zcb(0.04, 0.5, 0.04, 0.05, 5), rf.vasicek_zcb(0.04, 0.5, 0.04, 0.05 * math.sqrt(0.04), 5), 2e-3)
    p = [rf.vasicek_zcb(0.03, 0.3, 0.05, 0.01, T) for T in (1, 5, 10)]
    assert p[0] > p[1] > p[2] > 0


def test_arvore_ho_lee_reprecifica_curva():
    z = lambda t: 0.03 + 0.003 * t
    tree = rf.HoLeeTree(z, 5, 50, 0.01)
    # um título sem opção precificado na árvore bate com a curva
    straight = tree.price_bond(0.05, freq=1)
    close(straight, rf.price_from_curve(0.05, 5, z), 1e-8)


def test_callable_putable_oas_duration():
    z = lambda t: 0.04 + 0.002 * t
    tree = rf.HoLeeTree(z, 10, 100, 0.012)
    straight = tree.price_bond(0.06)
    callable_ = tree.price_bond(0.06, call_price=100.0, first_call_step=20)
    putable = tree.price_bond(0.06, put_price=100.0, first_call_step=20)
    assert callable_ < straight < putable
    # OAS zero quando o preço de mercado é o do modelo; positivo se o mercado paga menos
    close(rf.oas(callable_, tree, coupon=0.06, call_price=100.0, first_call_step=20), 0.0, 1e-8)
    assert rf.oas(callable_ - 1, tree, coupon=0.06, call_price=100.0, first_call_step=20) > 0
    # duration efetiva do callable menor que a do título sem opção
    d_call, c_call = rf.effective_duration(lambda s: tree.price_bond(0.06, call_price=100.0, first_call_step=20, shift=s), 1e-3)
    d_str, c_str = rf.effective_duration(lambda s: tree.price_bond(0.06, shift=s), 1e-3)
    assert d_call < d_str and c_call < c_str


def test_black76_paridades():
    F, K, T, s = 0.04, 0.045, 2.0, 0.25
    cap = rf.caplet(F, K, T, 0.5, 0.92, s)
    flo = rf.caplet(F, K, T, 0.5, 0.92, s, floor=True)
    close(cap - flo, 0.5 * 0.92 * (F - K), 1e-14)    # cap − floor = FRA
    ann = 4.2
    pay = rf.swaption(0.035, 0.035, 1.0, ann, 0.2, payer=True)
    rec = rf.swaption(0.035, 0.035, 1.0, ann, 0.2, payer=False)
    close(pay, rec, 1e-14)                            # ATM: payer = receiver


def test_credito():
    m1 = rf.merton(100, 70, 5, 0.03, 0.25)
    m2 = rf.merton(100, 90, 5, 0.03, 0.25)
    close(m1["equity"] + m1["debt"], 100.0, 1e-10)
    assert 0 < m1["spread"] < m2["spread"] and m1["pd_rn"] < m2["pd_rn"]
    # exemplo do livro: spread de 50 bp com recuperação de 10% -> prob. implícita ~0,56% ao ano
    close(rf.implied_default_prob(0.005, 0.10), 0.005556, 1e-5)
    close(rf.risky_zcb(5, 0.03, 0.02, 0.4), math.exp(-(0.03 + 0.012) * 5), 1e-14)


def test_mbs_prepagamento_encurta_vida():
    w0 = rf.weighted_average_life(rf.passthrough_cashflows(1e6, 0.06, 360, 0.0))
    w1 = rf.weighted_average_life(rf.passthrough_cashflows(1e6, 0.06, 360, 0.06))
    w2 = rf.weighted_average_life(rf.passthrough_cashflows(1e6, 0.06, 360, 0.20))
    assert w0 > w1 > w2
    flows = rf.passthrough_cashflows(1e6, 0.06, 360, 0.1)
    close(sum(p for _, _, p in flows), 1e6, 1e-3)    # todo o principal é devolvido


if __name__ == "__main__":
    fails = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            try:
                fn()
                print("ok  ", name)
            except Exception as e:  # noqa: BLE001
                fails += 1
                print("FALHA", name, "->", repr(e))
    print("todos os testes passaram" if not fails else f"{fails} falha(s)")
    sys.exit(1 if fails else 0)
