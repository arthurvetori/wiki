---
type: Trade Type
title: "Butterfly (opções)"
description: "Compra uma asa, vende duas no meio e compra a outra asa (1:-2:1). Risco limitado; aposta que o preço fica perto do strike central e que a vol cai."
tags: [butterfly, iron-butterfly, vol-vendida, risco-limitado]
x-wiki-asset-class: [opcoes-geral]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
  - id: wystup2006
    resource: ../fontes/wystup-2006-fx-options-structured-products.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Butterfly (opções)

**Montagem (calls ou puts):** +1 K₁, −2 K₂, +1 K₃, com strikes equidistantes. O **iron butterfly** dá a mesma exposição com puts embaixo e calls em cima (veja [paridade](../conceitos/paridade-put-call.md)).

| | Comprado (long butterfly) |
|---|---|
| Ganho máximo | no vencimento, com o preço em K₂ |
| Perda máxima | o débito pago (limitada) |
| Gregas | −gamma e −vega perto de K₂; +theta |

**Quando (Natenberg, cap. 11):** com a implícita **alta**, o long butterfly é uma alternativa ao straddle vendido com **risco limitado**. Com a implícita **baixa**, o short butterfly faz o papel do straddle comprado.

**Prático:** o valor do butterfly aproxima a densidade neutra ao risco em K₂ (Breeden-Litzenberger). Um butterfly com preço negativo indica **arbitragem** no smile.

## Regras que usam este trade

<!-- regras:auto -->
* [A margem de erro define o tamanho da posição](../regras/estrategias/margem-de-erro-define-tamanho.md) - Entre spreads com edge parecido, escolha o que aguenta mais erro de preço e de vol. Straddles e strangles são os que têm menos margem. Posição pequena se a margem é pequena; grande só se a margem é grande.
* [Implícita baixa: procure vega positivo; implícita alta: vega negativo](../regras/estrategias/vega-pelo-nivel-de-vol.md) - Compare a vol implícita com a sua previsão. Abaixo dela, monte spreads comprados em vol (straddle, strangle, backspread, calendar, butterfly vendido); acima, os vendidos.
* [Para vender vol, prefira estruturas com perda limitada](../regras/estrategias/prefira-risco-limitado-ao-vender-vol.md) - Butterflies, condors e ratio spreads com asa comprada expressam a visão de vol vendida com perda máxima conhecida. Straddles e strangles vendidos a seco expõem a saltos sem limite.
<!-- /regras:auto -->
