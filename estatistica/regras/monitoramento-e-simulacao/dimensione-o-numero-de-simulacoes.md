---
type: Trading Rule
title: "Dimensione o número de simulações pelo erro que você aceita"
description: "O erro de Monte Carlo cai com 1/√n: precisão 10 vezes maior custa 100 vezes mais simulações. Reporte sempre o erro-padrão da simulação e escolha n para que ele fique abaixo do que importa para a decisão."
tags: [monte-carlo, erro-padrao, precisao, simulacao]
x-wiki-asset-class: [estatistica]
x-wiki-trade-types: [simulacao-de-monte-carlo, teste-de-estrategia]
sources:
  - id: ross2009
    resource: ../../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Dimensione o número de simulações pelo erro que você aceita

> **Regra:**
> 1. Rode um piloto, estime o desvio s do resultado simulado e calcule `n = (1,96·s/h)²` para a meia-largura h desejada.
> 2. Reporte o resultado com o erro-padrão `s/√n`.
> 3. Para probabilidades pequenas (VaR de 99,9%, probabilidade de ruína), use técnicas de redução de variância ou amostragem por importância.

## Por que funciona
A média de n simulações independentes tem desvio s/√n (TCL); Ross deriva a regra para escolher o número de rodadas na seção 15.7.[^ross]

## Exemplo
Preço de uma opção com desvio do payoff descontado de 10: para precisão de ±0,01 com 95% de confiança, n ≈ (1,96·10/0,01)² ≈ 3,8 milhões de trajetórias; com uma variável de controle que reduz o desvio para 1, bastam ~38 mil. Calculado por `mc_runs_needed` em [`estatistica.py`](../../codigo/estatistica.py).

## Ressalvas
Mais simulações reduzem o erro **de simulação**, não o erro **do modelo**.

[^ross]: Ross (2009), seção 15.7.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Aplicação: simulação de Monte Carlo](../../trades/simulacao-de-monte-carlo.md), [Aplicação: testar se uma estratégia ganha dinheiro](../../trades/teste-de-estrategia.md)
<!-- /trades:auto -->
