---
type: Trading Rule
title: "Opere o spread de swap por z-score, medido contra a par yield ajustada"
description: "Spread de swap alto em relação à própria história indica crédito barato; baixo, caro. Meça contra a par yield da curva soberana ajustada, nunca contra a yield de um título específico."
tags: [swap-spread, z-score, credito, valor-relativo]
x-wiki-asset-class: [renda-fixa]
x-wiki-trade-types: [swap-spread]
x-wiki-book-section: "8.2.2"
sources:
  - id: martellini2003
    resource: ../../fontes/martellini-2003-fixed-income-securities.md
    title: "Martellini, Priaulet & Priaulet (2003), seção 8.2.2"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Opere o spread de swap por z-score, medido contra a par yield ajustada

> **Regra:**
> - Calcule o spread como **taxa swap − par yield ajustada** do soberano de mesmo prazo.
> - Z-score alto (por exemplo, acima de 2): o spread está **largo**. Compre o risco de crédito bancário (corporate AA contra Treasury, ou receba no swap contra o título).
> - Z-score baixo: o contrário. Desmonte quando o z-score cruzar o lado oposto.

## Por que funciona
O spread de swap mede o crédito bancário e a liquidez. Desvios extremos em janelas curtas tendem a reverter. No exemplo do livro, z = 3 na entrada e −2,5 na saída, três meses depois.[^martellini2003]

## Ressalvas
- Mudanças de regime (crises bancárias, mudança do índice de referência, como a saída da Libor) mudam o nível "normal" do spread.
- O z-score com janela de 60 dias é muito sensível à volatilidade da própria janela.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Trade de spread de swap](../../trades/swap-spread.md)
<!-- /trades:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), seção 8.2.2.
