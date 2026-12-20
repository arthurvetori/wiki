---
type: Trading Rule
title: "Use o vanna-volga como regra de bolso, não como modelo"
description: "O vanna-volga ajusta o preço Black-Scholes pelo custo de hedgear vanna e volga com RR e BF. É rápido e intuitivo, mas assume que o RR não tem volga e o BF não tem vanna, e precisa de ajustes por produto."
tags: [vanna-volga, exoticos, regra-de-bolso, risco-de-modelo]
x-wiki-asset-class: [opcoes-fx]
x-wiki-trade-types: [barreiras-e-touch, risk-reversal, strangle]
x-wiki-book-section: "3.1"
sources:
  - id: wystup2006
    resource: ../../fontes/wystup-2006-fx-options-structured-products.md
    title: "Wystup (2006), seção 3.1"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Use o vanna-volga como regra de bolso, não como modelo

> **Regra:**
> - Use o vanna-volga para **interpolar o smile** de vanillas (ele reproduz os pilares) e como **checagem rápida** de exóticos.
> - Em barreiras, multiplique o ajuste pela **probabilidade de não tocar**. Com `p = 1`, os double-no-touch ficam caros demais.
> - Desconfie de resultados perto da barreira e nas asas extremas. Confirme com um modelo de dinâmica.

## Por que funciona
Delta se hedgeia com spot, e vega com opções, mas um book vega-neutro ainda sofre com vanna e volga. O custo de neutralizá-las com risk reversals e butterflies líquidos é o "overhedge" que o mercado cobra.[^wystup2006]

## Ressalvas (do próprio Wystup)
- O método **assume** volga zero no RR e vanna zero no BF. Não é exato, e por isso exige cuidado e acumula exceções.
- A escolha do delta dos pilares (25%) é só pela liquidez.
- A aproximação de 1ª ordem é tão boa quanto a exata e mais rápida.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Barreiras, digitais e touch](../../trades/barreiras-e-touch.md), [Risk reversal](../../trades/risk-reversal.md), [Strangle](../../trades/strangle.md)
<!-- /trades:auto -->

[^wystup2006]: Wystup (2006), seção 3.1.
