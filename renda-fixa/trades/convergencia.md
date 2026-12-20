---
type: Trade Type
title: "Trade de convergência entre curvas"
description: "Aposta que duas curvas de juros vão se aproximar (por exemplo, um país entrando numa união monetária), por swaps forward ou por posições em pontos da curva."
tags: [convergencia, forward-swap, spread-entre-paises, valor-relativo]
x-wiki-asset-class: [renda-fixa]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Trade de convergência entre curvas

**Ideia (cap. 8.2.2):** quando um mercado deve convergir para outro (a Grécia entrando no euro em 2001 e, à época, a possível entrada do Reino Unido), o spread entre as curvas tende a fechar.[^martellini2003]

**Duas formas:**
- **Trades de forward:** ache o trecho da curva **forward** com a maior divergência e use **swaps forward**: receba onde as taxas estão mais altas e pague onde estão mais baixas.
- **Trades de curva:** posições em vértices específicos das duas curvas.

**Riscos:** o evento de convergência pode atrasar ou não acontecer. O risco de câmbio e as diferenças de liquidez entre os mercados também pesam.

**Relação:** é o mesmo raciocínio do [valor relativo entre países](../../macro-trading/trades/rates-valor-relativo.md) em macro-trading.

## Regras que usam este trade

<!-- regras:auto -->
* (nenhuma regra ainda)
<!-- /regras:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003).
