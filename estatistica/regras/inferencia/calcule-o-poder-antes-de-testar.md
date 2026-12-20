---
type: Trading Rule
title: "Calcule o poder antes de testar: um Sharpe de 0,5 precisa de ~25 anos"
description: "Para distinguir de zero um Sharpe anual de 0,5 com 5% de significância e 80% de poder são precisos cerca de 25 anos de dados. Saiba antes quanto dado é preciso para que o teste diga alguma coisa."
tags: [poder, tamanho-de-amostra, sharpe, erro-tipo-ii]
x-wiki-asset-class: [estatistica]
x-wiki-trade-types: [teste-de-estrategia, comparacao-de-estrategias]
sources:
  - id: ross2009
    resource: ../../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Calcule o poder antes de testar: um Sharpe de 0,5 precisa de ~25 anos

> **Regra:**
> 1. Antes de testar, calcule o **tamanho de amostra** necessário: `anos ≈ ((z_α + z_β)/SR)²`.
> 2. Se não há dados suficientes, um teste "não significativo" não prova nada: o teste não tinha poder.
> 3. Aumente o poder com mais **amplitude** (mais ativos independentes, mais mercados), não só com mais anos.

## Por que funciona
Ross mostra como calcular a probabilidade de erro tipo II e o n necessário para um poder desejado (seção 8.3, exemplos 8.3c e 8.3d).[^ross] O Sharpe anual é o retorno médio dividido pelo desvio; o t de T anos é `SR·√T`.

## Exemplo
| Sharpe anual | Anos para 80% de poder (α = 5%, unilateral) |
|---|---|
| 0,3 | ~69 |
| 0,5 | ~25 |
| 1,0 | ~6 |
| 2,0 | ~1,5 |

Por isso fatores com Sharpe de 0,3–0,5 só são "provados" com décadas de dados e em vários mercados, e por isso gestores com 3 anos de histórico não podem ser distinguidos de sorte. Calculado por `years_to_detect_sharpe` em [`estatistica.py`](../../codigo/estatistica.py).

## Ressalvas
A conta supõe retornos IID e normais; com caudas grossas o tamanho necessário é maior. Testar em vários mercados só ajuda se os resultados forem razoavelmente independentes.

[^ross]: Ross (2009), seção 8.3.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Aplicação: testar se uma estratégia ganha dinheiro](../../trades/teste-de-estrategia.md), [Aplicação: comparar estratégias, gestores ou regimes](../../trades/comparacao-de-estrategias.md)
<!-- /trades:auto -->
