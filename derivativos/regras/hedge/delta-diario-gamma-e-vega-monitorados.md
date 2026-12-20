---
type: Trading Rule
title: "Rebalanceie o delta todo dia; monitore gamma e vega e corte se crescerem"
description: "Na prática, as mesas zeram o delta pelo menos diariamente com o ativo, mas raramente mantêm gamma e vega neutros, que exigem outras opções. Elas monitoram esses números e reduzem a posição quando passam dos limites."
tags: [delta, gamma, vega, hedge-dinamico, limites]
x-wiki-asset-class: [derivativos-geral]
x-wiki-trade-types: [hedge-com-futuros]
x-wiki-book-section: "19"
sources:
  - id: hull2022
    resource: ../../fontes/hull-2022-options-futures-derivatives.md
    title: "Hull (2022), seção 19"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Rebalanceie o delta todo dia; monitore gamma e vega e corte se crescerem

> **Regra (prática descrita por Hull):**
> - **Delta:** zere pelo menos uma vez ao dia com o ativo ou o futuro.
> - **Gamma e vega:** monitore. Para neutralizá-los é preciso negociar **opções** (duas para zerar os dois). Faça isso quando passarem dos limites, ou corte a posição.
> - Evite **stop-loss** como estratégia de hedge (ficar descoberto fora do dinheiro e coberto dentro): parece barato, mas falha com idas e vindas em torno do strike.

## Por que funciona
O hedge de delta só protege de movimentos pequenos. O gamma mede o erro com movimentos grandes, e o vega, a exposição à vol, que o Black-Scholes assume constante.[^hull2022]

## Veja também
[Hedge dinâmico](../../../opcoes/conceitos/hedge-dinamico.md) e [gregas](../../../opcoes/conceitos/gregas.md) na seção de opções.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Hedge com futuros (curto ou comprado)](../../trades/hedge-com-futuros.md)
<!-- /trades:auto -->

[^hull2022]: Hull (2022), seção 19.
