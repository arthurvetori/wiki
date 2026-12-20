---
type: Trading Rule
title: "Implícita baixa: procure vega positivo; implícita alta: vega negativo"
description: "Compare a vol implícita com a sua previsão. Abaixo dela, monte spreads comprados em vol (straddle, strangle, backspread, calendar, butterfly vendido); acima, os vendidos."
tags: [estrategia, vega, vol-implicita, edge-teorico]
x-wiki-asset-class: [opcoes-geral]
x-wiki-trade-types: [straddle, strangle, butterfly, condor, ratio-spread, calendar, vertical]
x-wiki-book-section: "11"
sources:
  - id: natenberg2015
    resource: ../../fontes/natenberg-2015-option-volatility-pricing.md
    title: "Natenberg (2015), cap. 11"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Implícita baixa: procure vega positivo; implícita alta: vega negativo

> **Regra (Natenberg):**
> - **Implícita abaixo da sua previsão** (opções baratas): spreads com **vega positivo**: straddles e strangles comprados, butterflies e condors vendidos, backspreads (mais compradas que vendidas), calendars comprados.
> - **Implícita acima da sua previsão** (opções caras): spreads com **vega negativo**: straddles e strangles vendidos, butterflies e condors comprados, ratio spreads (mais vendidas que compradas), calendars vendidos.
> - **Verticais (cap. 12):** com opções baratas, monte o vertical **comprando** a opção mais perto do dinheiro; com opções caras, **vendendo** essa opção.
> - **Corolário para calendars:** long calendar com a implícita baixa e **esperando alta**; short calendar com a implícita alta e **esperando queda**.

## Por que funciona
Um spread só tem **edge teórico** se comprar o que está barato ou vender o que está caro em relação à **sua** vol. Quando todas as opções estão baratas (ou caras), só dá para ter edge nos dois lados com straddles e strangles. Os outros spreads pagam um pouco de edge em troca de menos risco.

## Ressalvas
- Straddles e strangles têm o maior edge e também o **maior risco**. Veja [margem de erro](margem-de-erro-define-tamanho.md).
- A regra assume que a sua previsão de vol é melhor que a do mercado. Veja [como prever](../volatilidade/previsao-mistura-recente-e-media.md).
- Ignore a regra se você espera que a implícita **descole** da realizada (por exemplo, mercado parado com implícita que continua alta favorece o long calendar).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Straddle](../../trades/straddle.md), [Strangle](../../trades/strangle.md), [Butterfly (opções)](../../trades/butterfly.md), [Condor](../../trades/condor.md), [Ratio spread e backspread](../../trades/ratio-spread.md), [Calendar spread (e time butterfly)](../../trades/calendar.md), [Vertical spread (bull e bear)](../../trades/vertical.md)
<!-- /trades:auto -->

[^natenberg2015]: Natenberg (2015), cap. 11.
