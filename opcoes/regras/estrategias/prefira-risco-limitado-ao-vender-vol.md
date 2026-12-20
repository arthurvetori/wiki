---
type: Trading Rule
title: "Para vender vol, prefira estruturas com perda limitada"
description: "Butterflies, condors e ratio spreads com asa comprada expressam a visão de vol vendida com perda máxima conhecida. Straddles e strangles vendidos a seco expõem a saltos sem limite."
tags: [vol-vendida, butterfly, condor, risco-de-cauda]
x-wiki-asset-class: [opcoes-geral]
x-wiki-trade-types: [butterfly, condor, ratio-spread, straddle]
x-wiki-book-section: "11, 13, 14"
sources:
  - id: natenberg2015
    resource: ../../fontes/natenberg-2015-option-volatility-pricing.md
    title: "Natenberg (2015), cap. 11, 13, 14"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Para vender vol, prefira estruturas com perda limitada

> **Regra:** quando a implícita está alta e você quer vender vol:
> - Prefira o **long butterfly** ou o **long condor** (ou as versões iron) ao straddle ou strangle vendido.
> - Num ratio spread, considere comprar uma asa extra mais longe (vira um butterfly desbalanceado) para limitar a cauda.
> - Aceite um edge menor em troca de uma perda máxima conhecida.

## Por que funciona
- Vender vol tem ganho médio positivo (veja [Opções são caras em média](../volatilidade/opcoes-caras-em-media.md)), mas perdas raras e grandes. Limitar a cauda muda a sobrevivência, não só o retorno.
- Os iron butterflies e iron condors permitem montar a mesma exposição com as opções mais líquidas (OTM). Veja [paridade put-call](../../conceitos/paridade-put-call.md).

## Ressalvas
- A asa comprada custa edge, porque também está "cara".
- Com skew forte, as asas de um lado ficam muito caras. Escolha o lado da proteção pelo skew.
- Natenberg lembra que "um bom spread é o que perde menos quando dá errado" (cap. 13).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Butterfly (opções)](../../trades/butterfly.md), [Condor](../../trades/condor.md), [Ratio spread e backspread](../../trades/ratio-spread.md), [Straddle](../../trades/straddle.md)
<!-- /trades:auto -->

[^natenberg2015]: Natenberg (2015), cap. 11, 13, 14.
