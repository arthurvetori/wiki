---
type: Trading Rule
title: "Aversão a risco quase não afeta juros EM"
description: "Evite risco cambial EM quando o VIX sobe, mas mantenha a duration EM alinhada à visão de juros americanos; só corte em choques de risco extremos."
tags: [vix, aversao-a-risco, usd-smile, duration]
x-wiki-asset-class: [emfx, em-rates]
x-wiki-trade-types: [duration-overweight, long-usd]
x-wiki-book-section: "2.7"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 2.7"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Aversão a risco quase não afeta juros EM

> **Regra:** com **aversão a risco em alta**, evite **risco cambial EM** (nem moedas de credores líquidos escapam). Já a **duration EM** deve seguir a visão de **juros americanos**. Só corte duration se temer uma mudança **muito grande** na aversão a risco.

## Evidência
- O beta ao VIX é muito negativo para crédito EM, negativo para EMFX e quase zero (levemente negativo) para juros EM.
- **Nenhuma moeda EM se valoriza de forma consistente com o VIX subindo**, nem SGD, KRW ou ILS, que são credores líquidos e poderiam ter um "efeito iene". Só o **CNY**, por ser muito administrado, chega perto de se descolar.
- Previsão perfeita: zerar a duration EM nos meses de VIX em alta teve **IR 1,4**, contra **1,6** de só carregar o índice. A regra ganha em 2008 e 2013, mas perde nos anos calmos.

## Sinal de alerta: o "sorriso do dólar"
- Normalmente o DXY se valoriza com aversão a risco. Quando o **beta do DXY (ou de EMFX) ao VIX fica negativo** num período de aversão a risco em alta, é **aviso** de força do USD em breve. Evite ficar vendido em USD e considere comprar USD.
- Exemplos: início/meio de 2008 e fim de 2017. Os dois foram seguidos de forte alta do USD. EMFX ignorou o VIX no fim de 2017 e sofreu em 2018.

## Veja também
- [Spreads de US HY são piores que alta do VIX](us-hy-pior-que-vix.md)
- [Sorriso do dólar](../../conceitos/usd-smile.md)

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Overweight em duration (EM rates)](../../trades/duration-overweight.md), [Comprado em USD / sair de risco EM](../../trades/long-usd.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 2.7.
