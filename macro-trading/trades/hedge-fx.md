---
type: Trade Type
title: "Hedge de carteira EMFX"
description: "Vender moedas de beta alto e carry baixo ou negativo (como HUF e SEK) para proteger uma carteira comprada em EM pagando pouco."
tags: [hedge, beta, carry-negativo, proxy-hedge]
x-wiki-asset-class: [emfx]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Hedge de carteira EMFX

**O que é:** um **proxy hedge**. Em vez de vender as moedas da carteira (carry alto e caro de vender), vende-se uma **cesta de moedas voláteis, com beta alto ao risco global e carry baixo ou negativo**.

## Como escolher (segundo o livro)
- Calcule o carry ajustado pelo beta ao índice EMFX e escolha as **3 mais baratas** (por exemplo, HUF, SEK, EUR e CZK em dezembro de 2018).

## Regras que usam este trade

<!-- regras:auto -->
* [Hedges baratos: moedas voláteis, com beta alto e carry baixo](../regras/emfx/hedges-baratos-emfx.md) - As melhores moedas para hedge têm beta maior que 1 ao risco global e carry baixo ou negativo; uma cesta das 3 mais baratas protege o índice EMFX.
<!-- /regras:auto -->
