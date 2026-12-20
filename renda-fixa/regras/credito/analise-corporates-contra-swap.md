---
type: Trading Rule
title: "Analise corporates contra a curva de swap, não contra Treasuries"
description: "O spread sobre swap isola o prêmio de crédito específico do emissor e evita o erro de modelo de escolher uma curva soberana. Use-o para rich/cheap entre corporates."
tags: [credito, swap, corporates, valor-relativo, spread]
x-wiki-asset-class: [renda-fixa]
x-wiki-trade-types: [rich-cheap, swap-spread]
x-wiki-book-section: "8.2.2"
sources:
  - id: martellini2003
    resource: ../../fontes/martellini-2003-fixed-income-securities.md
    title: "Martellini, Priaulet & Priaulet (2003), seção 8.2.2"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Analise corporates contra a curva de swap, não contra Treasuries

> **Regra:** para comparar corporates, meça o spread contra a **curva de swap**, não contra os Treasuries.

## Por que funciona
1. A curva de swap é uma referência **sem ambiguidade**. Para a curva soberana é preciso escolher uma cesta e um modelo, o que introduz erro de modelo.
2. O spread **corporate − swap** é o prêmio de crédito **específico** do emissor. O spread corporate − Treasury é o prêmio **total** (sistêmico + específico).[^martellini2003]

## Ressalvas
- A curva de swap também mudou de natureza (Libor → taxas overnight). Hoje, o spread sobre swap inclui a diferença entre crédito bancário e taxa livre de risco de forma diferente.
- Para crédito soberano EM, o livro de Willer usa outras referências. Veja [crédito EM](../../../macro-trading/regras/em-credit/index.md).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Valor relativo rich/cheap (contra a curva ajustada)](../../trades/rich-cheap.md), [Trade de spread de swap](../../trades/swap-spread.md)
<!-- /trades:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), seção 8.2.2.
