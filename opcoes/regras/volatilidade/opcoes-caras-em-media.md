---
type: Trading Rule
title: "Opções são caras em média, mas o seguro às vezes paga"
description: "Na maior parte do tempo, a vol implícita fica acima da realizada que vem depois: vender vol paga em média. Mas os poucos episódios em que a implícita fica muito abaixo geram perdas grandes."
tags: [premio-de-risco-de-variancia, vol-implicita, vol-realizada, seguro]
x-wiki-asset-class: [opcoes-geral]
x-wiki-trade-types: [straddle, strangle, variance-swap, hedge-com-opcoes]
x-wiki-book-section: "20"
sources:
  - id: natenberg2015
    resource: ../../fontes/natenberg-2015-option-volatility-pricing.md
    title: "Natenberg (2015), cap. 20"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Opções são caras em média, mas o seguro às vezes paga

> **Regra:** trate a vol implícita como um **preço de seguro**, com margem para quem vende. Vender vol sistematicamente tende a dar lucro, mas:
> - **dimensione** pela perda em crise, não pelo ganho médio;
> - prefira estruturas com **perda limitada** (butterflies, condors, ratios com proteção) a straddles vendidos a seco;
> - não venda vol logo depois de um choque, quando a realizada ainda está alta e o "seguro" pode ser barato.

## Evidência (Natenberg, S&P 500, 2002–2010)
- A implícita ATM de 3 e 12 meses ficou, em geral, **acima** da realizada futura, em até ~10 pontos.
- Em 2008, a implícita de 3 meses chegou a ficar ~50 pontos **abaixo** da realizada num momento e ~20 acima em outro.[^natenberg2015]

## Por que funciona
1. Compradores pagam um prêmio pelo seguro contra explosões de vol.
2. Quem vende cobra o custo do hedge dinâmico.
3. O modelo tem imperfeições que o preço incorpora.

## Ressalvas
- Os números do livro são de um índice de ações num período específico. O prêmio varia por ativo e por época.
- A distribuição do P&L de quem vende é assimétrica: muitos ganhos pequenos e poucas perdas enormes. O índice de Sharpe esconde esse risco.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Straddle](../../trades/straddle.md), [Strangle](../../trades/strangle.md), [Variance swap e contratos de volatilidade](../../trades/variance-swap.md), [Hedge com opções (put protetora e venda coberta)](../../trades/hedge-com-opcoes.md)
<!-- /trades:auto -->

[^natenberg2015]: Natenberg (2015), cap. 20.
