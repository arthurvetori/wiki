---
type: Trading Rule
title: "Use uma fração de Kelly, nunca o Kelly cheio"
description: "Kelly maximiza o crescimento se μ e σ forem conhecidos. Como μ é estimado com muito erro, apostar o Kelly cheio leva facilmente a 2× Kelly, onde o crescimento é zero. Use metade ou menos."
tags: [kelly, alavancagem, dimensionamento, erro-de-estimacao]
x-wiki-asset-class: [quant-acoes, quant-multiativos]
x-wiki-trade-types: [trend-following, multifator, carry-multiativos]
sources:
  - id: metodo
    resource: ../../fontes/metodologia-de-backtest-e-execucao.md
    title: "Referências de metodologia de backtest"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Use uma fração de Kelly, nunca o Kelly cheio

> **Regra:**
> 1. Calcule a alavancagem de Kelly `f* = (μ−r)/σ²` como **teto teórico**.
> 2. Opere com **metade de Kelly** ou menos.
> 3. Use μ descontado (por exemplo, metade do backtest, ver [decaimento](../pesquisa-e-backtest/espere-decaimento-pos-publicacao.md)).

## Por que funciona
O crescimento `g(f) = r + f(μ−r) − f²σ²/2` é uma parábola: meio Kelly dá 75% do crescimento com metade da volatilidade; 2× Kelly dá crescimento zero com o dobro da volatilidade. Superestimar μ pelo dobro, coisa comum, leva exatamente a 2× Kelly.

## Evidência
Kelly (1956) e Thorp (2006), que usou o critério em blackjack e em fundos, recomendam frações para controlar drawdowns e erro de estimação.[^kelly] O teste `test_kelly_maximiza_crescimento_e_dobro_zera` em [`test_quant.py`](../../codigo/test_quant.py) verifica a parábola.

## Ressalvas
Kelly ignora caudas grossas, saltos e restrições de margem. Para estratégias com assimetria negativa, a fração deve ser ainda menor.

[^kelly]: Kelly (1956), *Bell System Technical Journal* 35(4); Thorp (2006).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Trend following (time-series momentum)](../../trades/trend-following.md), [Carteira multifator (valor + momentum + carry + qualidade)](../../trades/multifator.md), [Carry multiativos](../../trades/carry-multiativos.md)
<!-- /trades:auto -->
