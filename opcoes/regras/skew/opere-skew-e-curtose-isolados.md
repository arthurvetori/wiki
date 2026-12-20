---
type: Trading Rule
title: "Opere skew com risk reversal vega-neutro e curtose com dragonfly"
description: "Para apostar só na inclinação do smile, use risk reversals com pernas de mesmo vega e hedge de delta. Para apostar só nas asas, compre ou venda strangles contra straddles na proporção vega-neutra."
tags: [skew, curtose, risk-reversal, strangle, dragonfly]
x-wiki-asset-class: [opcoes-geral, opcoes-fx]
x-wiki-trade-types: [risk-reversal, strangle, straddle]
x-wiki-book-section: "24"
sources:
  - id: natenberg2015
    resource: ../../fontes/natenberg-2015-option-volatility-pricing.md
    title: "Natenberg (2015), cap. 24"
  - id: wystup2006
    resource: ../../fontes/wystup-2006-fx-options-structured-products.md
    title: "Wystup (2006), seção 3.1"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Opere skew com risk reversal vega-neutro e curtose com dragonfly

> **Regra (Natenberg, cap. 24):**
> - **Skew (assimetria):** risk reversal com puts e calls ~25Δ, escolhidas com o **mesmo vega**, e o delta zerado com o ativo. Fica exposto sobretudo à **inclinação**.
> - **Curtose (curvatura):** strangle comprado (ou vendido) mais straddle ATM no sentido oposto, na proporção que zera o vega (por exemplo, 2 strangles para 1 straddle: o "dragonfly"). Fica exposto às **asas**.
> - **Entre vencimentos:** se dois prazos têm skews inconsistentes, compre o skew de um e venda o do outro.

## Por que funciona
As opções de 25Δ são as mais sensíveis à inclinação do smile. As ATM são neutras à curtose, então servem para zerar o vega sem mexer na curvatura.

## Em FX
O mercado cota diretamente **RR** (skew) e **BF** (curtose). Veja [convenções de FX](../../conceitos/convencoes-fx.md). O [vanna-volga](../../modelos/vanna-volga.md) mostra que o custo do smile é linear nesses dois números.[^wystup2006]

## Ressalvas
- As gregas mudam com o mercado: a neutralidade inicial se perde e exige ajustes.
- Isolar o skew deixa resíduos de vanna e volga.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Risk reversal](../../trades/risk-reversal.md), [Strangle](../../trades/strangle.md), [Straddle](../../trades/straddle.md)
<!-- /trades:auto -->

[^natenberg2015]: Natenberg (2015), cap. 24.
[^wystup2006]: Wystup (2006), seção 3.1.
