---
type: Trade Type
title: "Comprado em USD / sair de risco EM"
description: "Ficar comprado em USD contra EMFX ou reduzir o risco EM quando os sinais de estresse global acendem."
tags: [usd, aversao-a-risco, us-hy, reducao-de-risco]
x-wiki-asset-class: [emfx, em-credit]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Comprado em USD / sair de risco EM

**O que é:** ficar **comprado em USD contra EMFX** ou simplesmente **reduzir o risco EM**.

## Sinais do livro
- Spreads de **US HY abrindo** (o pior fator para EM).
- **Beta do DXY ou de EMFX ao VIX negativo** durante aversão a risco (aviso de força do USD em breve).
- **Curva americana desinvertendo** (crédito EM). Vendas de mais de 100 bp em 3 meses nos UST.

## Regras que usam este trade

<!-- regras:auto -->
* [Aversão a risco quase não afeta juros EM](../regras/macro-global/aversao-risco-juros-em.md) - Evite risco cambial EM quando o VIX sobe, mas mantenha a duration EM alinhada à visão de juros americanos; só corte em choques de risco extremos.
* [Spreads de US HY em alta são piores que a alta do VIX](../regras/macro-global/us-hy-pior-que-vix.md) - Todas as classes EM têm beta positivo ao retorno de US HY; spreads de HY abrindo são o pior momento para estar comprado em EM.
<!-- /regras:auto -->
