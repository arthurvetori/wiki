---
type: Trade Type
title: "Reduzir risco EM"
description: "Cortar posições compradas em EM (FX, crédito e, em casos extremos, duration) diante de sinais de estresse global."
tags: [usd, aversao-a-risco, us-hy, reducao-de-risco]
x-wiki-asset-class: [emfx, em-credit]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Reduzir risco EM

**O que é:** ficar **comprado em USD contra EMFX** ou simplesmente **reduzir o risco EM**.

## Sinais do livro
- Spreads de **US HY abrindo** (o pior fator para EM).
- **Beta do DXY ou de EMFX ao VIX negativo** durante aversão a risco (aviso de força do USD em breve).
- **Curva americana desinvertendo** (crédito EM). Vendas de mais de 100 bp em 3 meses nos UST.

## Regras que usam este trade

<!-- regras:auto -->
* [Crédito EM: opere o ciclo e saia quando a curva americana desinverter](../regras/em-credit/operar-ciclo-de-credito.md) - Não há compressão estrutural do EM HY (faixa de 250-500 bp); o ciclo segue o US HY. Saia de compras em crédito quando a curva americana inverter e depois desinverter, ou já na inversão se a crise vier de EM.
* [Spreads de US HY em alta são piores que a alta do VIX](../regras/macro-global/us-hy-pior-que-vix.md) - Todas as classes EM têm beta positivo ao retorno de US HY; spreads de HY abrindo são o pior momento para estar comprado em EM.
<!-- /regras:auto -->
