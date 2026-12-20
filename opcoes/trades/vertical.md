---
type: Trade Type
title: "Vertical spread (bull e bear)"
description: "Compra e vende opções do mesmo tipo e vencimento com strikes diferentes. É uma aposta direcional com risco e ganho limitados; a escolha dos strikes define a exposição à vol."
tags: [vertical, bull-spread, bear-spread, direcional]
x-wiki-asset-class: [opcoes-geral, opcoes-fx]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
  - id: wystup2006
    resource: ../fontes/wystup-2006-fx-options-structured-products.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Vertical spread (bull e bear)

**Montagem:** bull call spread = +call K₁, −call K₂ (K₁ < K₂). Bear put spread = +put K₂, −put K₁.

- **Direcional e limitado:** o ganho máximo é a distância entre os strikes menos o custo.
- **Vol:** um vertical com o spot no meio dos strikes é quase vega-neutro. Se as duas opções estão fora do dinheiro, é **comprado em vol**; se estão dentro, é **vendido** (Natenberg, cap. 12).
- **Escolha (Natenberg):** com a implícita alta, prefira verticais que **vendam** a opção mais próxima do dinheiro. Com a implícita baixa, que **comprem** essa opção.
- **Em FX:** Wystup trata call e put spreads como estratégias básicas de hedge corporativo (seção 1.4.1).

## Regras que usam este trade

<!-- regras:auto -->
* [Implícita baixa: procure vega positivo; implícita alta: vega negativo](../regras/estrategias/vega-pelo-nivel-de-vol.md) - Compare a vol implícita com a sua previsão. Abaixo dela, monte spreads comprados em vol (straddle, strangle, backspread, calendar, butterfly vendido); acima, os vendidos.
<!-- /regras:auto -->
