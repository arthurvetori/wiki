---
type: Concept
title: "Dimensionamento de posição: Kelly, vol targeting e paridade de risco"
description: "Como decidir o tamanho: a fração de Kelly que maximiza o crescimento, por que usar metade dela, alvo de volatilidade e alocação por contribuição de risco."
tags: [kelly, vol-targeting, risk-parity, alavancagem, dimensionamento]
x-wiki-asset-class: [quant-acoes, quant-multiativos]
sources:
  - id: metodo
    resource: ../fontes/metodologia-de-backtest-e-execucao.md
    title: "Referências de metodologia de backtest"
  - id: fatores
    resource: ../fontes/fatores-e-anomalias.md
    title: "Referências de fatores e anomalias"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Dimensionamento de posição: Kelly, vol targeting e paridade de risco

## Critério de Kelly
Para um ativo com excesso de retorno esperado μ−r e volatilidade σ (tempo contínuo), a alavancagem que maximiza o crescimento logarítmico de longo prazo é `f* = (μ−r)/σ²`. O crescimento esperado com alavancagem f é `g(f) = r + f(μ−r) − f²σ²/2`.[^kelly]

- Com **2× Kelly** o crescimento esperado volta a zero (sem contar r); acima disso é negativo.
- **Meio Kelly** dá 75% do crescimento com metade da volatilidade. Como μ é estimado com muito erro, quase todo praticante usa frações (Thorp, 2006).[^thorp]
- Com vários ativos: `f* = Σ⁻¹(μ − r)`, sensível a erros em μ e Σ.

## Vol targeting
Escalar a posição por `σ_alvo / σ̂_recente`. Funciona porque a volatilidade é previsível e, em vários fatores, não é acompanhada de retorno maior: cortar a exposição em períodos agitados melhora o Sharpe (Moreira e Muir, 2017; Barroso e Santa-Clara, 2015). Veja o [trade](../trades/vol-targeting.md).

## Paridade de risco
Em vez de pesos de capital, iguala a **contribuição de risco** de cada ativo: `w_i·(Σw)_i` igual para todos. Com ativos de correlação parecida, isso dá pesos ∝ 1/σ_i. Como títulos ficam com peso alto, a carteira costuma ser alavancada para chegar à volatilidade desejada. Veja [risk parity](../trades/risk-parity.md).

Implementação: `kelly_fraction`, `log_growth`, `vol_target_weight`, `tsmom_positions` em [`quant.py`](../codigo/quant.py).

[^kelly]: Kelly (1956), *Bell System Technical Journal* 35(4).
[^thorp]: Thorp (2006), em *Handbook of Asset and Liability Management*.
