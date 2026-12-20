---
type: Trading Rule
title: "Use a vol implícita dos calendars para achar meses caros e baratos"
description: "Calcule a vol forward (ou a vol única que zera cada calendar spread) entre vencimentos vizinhos. Meses fora da curva suavizada indicam calendars e time butterflies com vantagem."
tags: [vol-forward, calendario, estrutura-a-termo, valor-relativo]
x-wiki-asset-class: [opcoes-geral, opcoes-fx]
x-wiki-trade-types: [calendar]
x-wiki-book-section: "20"
sources:
  - id: natenberg2015
    resource: ../../fontes/natenberg-2015-option-volatility-pricing.md
    title: "Natenberg (2015), cap. 20"
  - id: clark2011
    resource: ../../fontes/clark-2011-fx-option-pricing.md
    title: "Clark (2011), seção 4.2"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Use a vol implícita dos calendars para achar meses caros e baratos

> **Regra:** não olhe só se a vol "como um todo" está cara ou barata. Compare **os meses entre si**:
> 1. Para cada par de vencimentos vizinhos, calcule a **vol forward** `√[(σ₂²t₂ − σ₁²t₁)/(t₂−t₁)]` ou a vol implícita do calendar.
> 2. Plote sobre a curva ATM suavizada. Meses com vol forward muito acima da vizinhança estão **caros**, e muito abaixo, **baratos**.
> 3. Compre o calendar barato e venda o caro (um **time butterfly**).

## Evidência (exemplo de Natenberg, EuroStoxx 50, fevereiro de 2010)
As vols implícitas dos calendars mostraram junho de 2010 barato em relação aos vizinhos e setembro caro. Isso sugeria comprar o calendar abril/junho e vender o junho/setembro.[^natenberg2015]

## Ressalvas
- Variância forward **negativa** é arbitragem ou erro de dado: confira antes.
- Eventos com data marcada (eleições, decisões de BC, resultados) **justificam** um mês mais caro. Não é distorção.
- Clark usa a mesma aditividade para interpolar a superfície no tempo (flat forward). Veja [estrutura a termo](../../conceitos/estrutura-a-termo-vol.md).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Calendar spread (e time butterfly)](../../trades/calendar.md)
<!-- /trades:auto -->

[^natenberg2015]: Natenberg (2015), cap. 20.
[^clark2011]: Clark (2011), seção 4.2.
