"""Testes de derivativos.py (exemplos numéricos do Hull e propriedades). Rode: python derivativos/codigo/test_derivativos.py"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import derivativos as d  # noqa: E402


def close(a, b, tol):
    assert abs(a - b) <= tol, f"{a} != {b} (tol {tol})"


def test_forward_custo_de_carregamento():
    close(d.forward_price(100, 0.05, 1), 100 * math.exp(0.05), 1e-12)
    # moeda: q = juro externo; renda conhecida reduz o forward
    assert d.forward_price(100, 0.05, 1, q=0.02) < d.forward_price(100, 0.05, 1)
    assert d.forward_price(100, 0.05, 1, income_pv=3) < d.forward_price(100, 0.05, 1)
    close(d.forward_value(105, 100, 0.05, 2), 5 * math.exp(-0.1), 1e-12)


def test_hedge_minima_variancia():
    # exemplo clássico do Hull (cap. 3): ρ=0,928, σS=0,0263, σF=0,0313 -> h*≈0,78
    h = d.min_variance_hedge_ratio(0.0263, 0.0313, 0.928)
    close(h, 0.78, 0.005)                                   # o livro reporta 0,78
    close(d.hedge_contracts(h, 2_000_000, 42_000), 37.0, 0.2)   # e 37 contratos
    # beta: zerar o beta de uma carteira de 5,05 milhões com β=1,5 em futuros de 1010 × 250
    close(d.beta_hedge_contracts(1.5, 5_050_000, 1010, 250), -30.0, 1e-9)


def test_ajuste_de_convexidade_futuro():
    fwd = d.futures_convexity_adjustment(0.06, 0.012, 8, 8.25)
    assert fwd < 0.06
    close(0.06 - fwd, 0.5 * 0.012 ** 2 * 8 * 8.25, 1e-15)


def test_var_es():
    v, e = d.var_es_normal(1.0, 0.99)
    close(v, 2.3263, 1e-4)
    close(e, 2.6652, 1e-4)
    rng = np.random.default_rng(0)
    vh, eh = d.var_es_historical(rng.standard_normal(400_000), 0.99)
    close(vh, v, 0.03)
    close(eh, e, 0.04)
    assert eh > vh   # ES sempre >= VaR


def test_probabilidades_e_cds():
    close(d.hazard_from_spread(0.018, 0.4), 0.03, 1e-15)
    q = d.interval_default_probs([1, 2, 3], [0.01, 0.012, 0.013], 0.4)
    assert np.all(q > 0)
    close(q.sum(), 1 - math.exp(-0.013 * 3 / 0.6), 1e-12)
    s = d.cds_par_spread(0.02, 0.4, 0.03, 5)
    close(s, 0.02 * 0.6, 3e-4)       # spread ≈ λ(1−R)


def test_netting_exemplo_hull():
    net, gross = d.netted_exposure([10, 30, -25])
    assert (net, gross) == (15.0, 40.0)


def test_colateral_quatro_casos_hull():
    # cure period de 20 dias; valores para o banco em t e 20 dias antes (seção 24.7)
    assert d.collateralized_exposure(50, 45) == 5.0
    assert d.collateralized_exposure(50, 55) == 0.0
    assert d.collateralized_exposure(-50, -45) == 0.0
    assert d.collateralized_exposure(-50, -55) == 5.0


def test_cva_forward_de_ouro_hull():
    # Hull 24.7: compra 1 mi oz em 2 anos a 1500; F0=1600; σ=20%; r=5%; R=30%; q1=2%, q2=3% -> CVA ≈ 5,77 (por oz)
    F0, K, s, r, T, R = 1600, 1500, 0.2, 0.05, 2.0, 0.3
    v = [(1 - R) * d.forward_expected_exposure_pv(F0, K, s, r, T, t) for t in (0.5, 1.5)]
    close(v[0], 92.67, 0.01)
    close(v[1], 130.65, 0.01)
    cva = d.cva_discrete([0.02, 0.03], v)
    close(cva, 5.77, 0.005)
    f_nd = d.forward_value(F0, K, r, T)
    close(f_nd, 90.48, 0.005)
    close(d.xva_total(f_nd, cva=cva), 84.71, 0.01)


def test_cva_opcao_unica_hull():
    # opção sem colateral de 3,00; spread de 1,5% em 2 anos -> 3·e^{−0,03} = 2,91
    cva = d.cva_single_payoff(3.0, 0.015, 2)
    close(3.0 - cva, 2.911, 1e-3)


def test_perfil_de_exposicao_monte_carlo_bate_com_analitico():
    F0, K, s, r, T = 1600, 1500, 0.2, 0.05, 2.0
    times = [0.5, 1.0, 1.5]
    mtm = d.simulate_forward_mtm(F0, K, s, r, T, times, paths=200_000)
    ee, ene, pfe = d.exposure_profile(mtm)
    for t, e in zip(times, ee):
        # EE(t) descontada até t = e^{rt}·VP da exposição esperada
        analit = d.forward_expected_exposure_pv(F0, K, s, r, T, t) * math.exp(r * t)
        close(e, analit, 0.01 * analit)
    assert np.all(pfe > ee) and np.all(ene <= 0)
    assert ee[2] > ee[0]   # exposição de um forward cresce com o tempo


def test_fva_mva_kva():
    times = np.array([0.5, 1.0, 1.5, 2.0])
    ee = np.array([10, 12, 13, 12.0])
    ene = np.array([-4, -5, -5, -4.0])
    total, fca, fba = d.fva(ee, ene, times, 0.01, 0.03)
    assert fca > fba > 0 and abs(total - (fca - fba)) < 1e-12
    # spread marginal (Hull-White) menor que o médio -> FVA menor
    assert d.fva(ee, ene, times, 0.003, 0.03)[0] < total
    im = d.initial_margin_proxy(1e6, 0.01)          # 99%, 10 dias
    close(im, 2.3263 * 1e6 * 0.01 * math.sqrt(10), 1e2)
    m = d.mva(np.full(4, im), times, 0.012, 0.002, 0.03)
    assert m > 0
    assert d.mva(np.full(4, im), times, 0.002, 0.002, 0.03) == 0.0   # margem remunerada ao custo de captação: MVA zero
    close(d.sa_ccr_ead(10, 5), 21.0, 1e-12)
    k = d.kva(np.full(4, 8.0), times, 0.10, 0.03)
    assert k > 0
    assert d.kva(np.full(4, 8.0), times, 0.0, 0.03) == 0.0          # visão de Modigliani-Miller: custo marginal ~0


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
