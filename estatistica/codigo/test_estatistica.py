"""Testes de estatistica.py com exemplos de Ross (4ª ed.). Rode: python estatistica/codigo/test_estatistica.py"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import estatistica as e  # noqa: E402

SINAL = [5, 8.5, 12, 15, 7, 9, 7.5, 6.5, 10.5]  # exemplos 7.3a e 7.3e


def close(a, b, tol):
    assert abs(a - b) <= tol, (a, b)


def test_chebyshev_ex_2_4a():
    close(e.chebyshev_min_fraction(1.5), 5 / 9, 1e-12)  # "pelo menos 55,55%"
    close(e.one_sided_chebyshev_max_fraction(1.0), 0.5, 1e-12)


def test_bayes_ex_3_7d():
    close(e.bayes_posterior(0.005, 0.99, 0.01), 0.3322, 5e-5)


def test_binomial_ex_5_1e_e_5_1f():
    p = e.binom_pmf_table(6, 0.4)
    for got, want in zip(p, [.0467, .1866, .3110, .2765, .1382, .0369, .0041]):
        close(got, want, 6e-5)
    q = e.binom_pmf_table(100, 0.75)
    close(q[70], 0.04575381, 1e-7)
    close(q[:71].sum(), 0.14954105, 1e-7)


def test_poisson_ex_5_2a():
    close(1 - math.exp(-3), 0.9502, 5e-5)


def test_normal_ex_5_5a():
    from scipy.stats import norm
    close(norm.cdf(11, 3, 4), .9772, 5e-5)
    close(norm.sf(-1, 3, 4), .8413, 5e-5)
    close(norm.cdf(7, 3, 4) - norm.cdf(2, 3, 4), .4400, 1e-4)


def test_tcl_ex_6_3a():
    z, p = e.clt_prob_sum_exceeds(25000, 320, 540, 8.3e6)
    close(z, 3.51, 0.005)
    close(p, 0.00023, 0.00002)


def test_intervalos_ex_7_3a_7_3b_7_3e():
    lo, hi = e.z_interval(SINAL, sigma=2)
    close(lo, 7.69, 0.005)
    close(hi, 10.31, 0.005)
    close(e.z_interval(SINAL, 2, side="lower")[0], 7.903, 0.001)
    lo, hi = e.t_interval(SINAL)
    close(np.std(SINAL, ddof=1), 3.082, 0.001)
    close(lo, 6.63, 0.005)
    close(hi, 11.37, 0.005)


def test_teste_z_ex_8_3a_8_3b():
    z, p = e.z_test(9.5, 8, 2, 5)
    close(z, 1.68, 0.005)
    assert 0.05 < p < 0.10  # aceita a 5%, rejeitaria a 10%
    _, p = e.z_test(8.5, 8, 2, 5)
    close(p, 0.576, 0.001)


def test_poder_e_tamanho_de_amostra():
    assert abs(e.z_test_power(0, 0, 1, 10) - 0.05) < 1e-12  # sob H0, poder = α
    n = e.sample_size_for_mean(0.5, 1.0)
    assert e.z_test_power(0, 0.5, 1, n) >= 0.80 > e.z_test_power(0, 0.5, 1, n - 1)
    close(e.years_to_detect_sharpe(0.5), 24.7, 0.1)  # (1,645 + 0,842)² / 0,25


def test_regressao_ex_9_2a():
    x = [46, 53, 29, 61, 36, 39, 47, 49, 52, 38, 55, 32, 57, 54, 44]
    y = [12, 15, 7, 17, 10, 11, 11, 12, 14, 9, 16, 8, 18, 14, 12]
    r = e.ols(x, y)
    close(r["a"], -2.51, 0.005)
    close(r["b"], 0.32, 0.005)
    close(r["Sxy"], 416.2, 0.05)
    close(r["Sxx"], 1287.73, 0.005)
    close(r["Syy"], 147.6, 0.05)
    close(r["SSR"], 13.08, 0.005)
    assert 1.0 < e.durbin_watson(r["std_resid"]) < 3.0


def test_mqp_da_mais_peso_a_quem_tem_menos_ruido():
    rng = np.random.default_rng(1)
    x = np.linspace(1, 10, 200)
    sd = 0.1 * x**2
    y = 1 + 2 * x + rng.normal(0, sd)
    a, b = e.wls(x, y, 1 / sd**2)
    close(b, 2.0, 0.1)


def test_qui_quadrado_ex_11_2a():
    obs = [90, 100, 87, 96, 101, 86, 119, 118, 121, 114, 113, 106]
    t, p = e.chi2_goodness_of_fit(obs)
    close(t, 17.192, 0.001)
    close(p, 0.1023, 0.0005)


def test_runs_ex_12_5a():
    seq = "WWWLWWLWWLWLWWLWWWWLWLWWWLWLWL"
    r, p = e.runs_test([c == "W" for c in seq])
    assert r == 20
    close(p, 0.01845, 0.00005)


def test_sinal_e_postos():
    close(e.signed_rank_statistic([4.2, 1.8, 5.3, 1.7], 2), 1 + 2, 1e-12)  # ex. 12.3a: T = 3
    assert e.sign_test(np.r_[np.ones(15), -np.ones(5)]) < 0.05


def test_ewma_ex_13_6c():
    x = [9.617728, 10.25437, 9.867195, 10.79338, 10.60699, 10.48396, 13.33961, 9.462969]
    w, ucl, lcl, _ = e.ewma_chart(x, mu=10, sigma=1, alpha=2 / 9)
    for got, want in zip(w, [9.915051, 9.990456, 9.963064, 10.14758, 10.24967, 10.30174, 10.97682, 10.64041]):
        close(got, want, 2e-5)


def test_cusum_detecta_desvio_pequeno_antes_do_shewhart():
    rng = np.random.default_rng(7)
    x = np.r_[rng.normal(0, 1, 50), rng.normal(1, 1, 100)]  # desvio de 1σ no t = 50
    _, alarm = e.cusum(x, 0, 1, d=0.5, h=5)
    assert alarm is not None and alarm >= 50
    shewhart = np.nonzero(x > 3)[0]
    first_shewhart = next((t for t in shewhart if t >= 50), 10**9)
    assert alarm < first_shewhart


def test_bootstrap_ex_15_3d():
    psat = [522, 474, 644, 708, 466, 534, 422, 480, 502, 655, 418, 464, 600, 412, 530, 564]
    close(np.mean(psat), 524.7, 0.05)
    close(e.bootstrap_prob_within(psat, 5, rng=0), 0.1801, 0.01)
    close(e.bootstrap_prob_within(psat, 10, rng=0), 0.3542, 0.01)


def test_permutacao_exata_e_aleatoria_concordam():
    x, y = [1.2, 2.3, 3.1, 2.8], [3.9, 4.4, 3.5, 5.0, 4.1]
    exact = e.exact_permutation_test(x, y)
    approx = e.permutation_test_mean_diff(x, y, 20000, rng=3)
    close(exact, approx, 0.01)


def test_newey_west_maior_com_autocorrelacao():
    rng = np.random.default_rng(5)
    eps = rng.normal(0, 1, 5000)
    ar = np.zeros_like(eps)
    for t in range(1, eps.size):
        ar[t] = 0.5 * ar[t - 1] + eps[t]
    iid_se = ar.std(ddof=1) / math.sqrt(ar.size)
    assert e.newey_west_se(ar, lags=20) > 1.4 * iid_se  # variância de longo prazo ≈ 3× a ingênua


def test_bootstrap_estacionario_preserva_tamanho_e_valores():
    x = np.arange(100.0)
    s = e.stationary_bootstrap_sample(x, 10, rng=1)
    assert s.size == 100 and set(s) <= set(x)
    assert np.mean(np.diff(s) == 1) > 0.8  # blocos contíguos


def test_numero_de_simulacoes():
    assert e.mc_runs_needed(1.0, 0.01) == math.ceil((1.959963984540054 / 0.01) ** 2)


def test_variancia_da_soma():
    close(e.var_of_sum([1, 1], [[1, 0], [0, 1]]), 2, 1e-12)
    close(e.var_of_sum([1, 1], [[1, 1], [1, 1]]), 4, 1e-12)


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t()
        print("ok", t.__name__)
    print(f"{len(tests)} testes passaram")
