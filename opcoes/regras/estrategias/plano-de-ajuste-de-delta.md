---
type: Trading Rule
title: "Escolha como vai ajustar o delta antes de entrar"
description: "Ajuste em intervalos fixos, por limite de delta, por 'feeling' ou não ajuste. Comprado em gamma, você ajusta contra a tendência; vendido, a favor. Combine a frequência de ajuste com o seu estilo."
tags: [delta, ajuste, gamma, hedge-dinamico, estilo]
x-wiki-asset-class: [opcoes-geral]
x-wiki-trade-types: [straddle, strangle, ratio-spread]
x-wiki-book-section: "11, 13"
sources:
  - id: natenberg2015
    resource: ../../fontes/natenberg-2015-option-volatility-pricing.md
    title: "Natenberg (2015), cap. 11, 13"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Escolha como vai ajustar o delta antes de entrar

> **Regra:** defina o plano de ajuste **antes** de abrir a posição:
> 1. **Intervalos fixos:** casam com a vol usada no modelo (vol de retornos diários → ajuste diário).
> 2. **Limite de delta:** ajuste quando passar de ±X deltas (X depende do capital e da experiência).
> 3. **Feeling:** legítimo se você de fato tem leitura de suportes e resistências.
> 4. **Não ajustar:** aceita todo o risco direcional.
>
> E alinhe com o seu estilo: **comprado em gamma** ajusta **contra** a tendência (vende altas, compra quedas); **vendido em gamma** ajusta **a favor** dela.

## Por que funciona (Natenberg)
- Quem gosta de seguir tendência pode estar comprado em gamma e ajustar **pouco**, ou vendido e ajustar **muito**.
- Quem prefere operar contra a tendência pode estar vendido em gamma e ajustar pouco, ou comprado e ajustar muito.[^natenberg2015]

## Trade-offs
| Ajustar mais | Ajustar menos |
|---|---|
| resultado mais perto do teórico | mais dispersão (depende do caminho) |
| mais custo de transação | menos custo |
| bom para vendido em gamma em mercado com tendência | bom para comprado em gamma em mercado com tendência |

Veja [hedge dinâmico](../../conceitos/hedge-dinamico.md).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Straddle](../../trades/straddle.md), [Strangle](../../trades/strangle.md), [Ratio spread e backspread](../../trades/ratio-spread.md)
<!-- /trades:auto -->

[^natenberg2015]: Natenberg (2015), cap. 11, 13.
