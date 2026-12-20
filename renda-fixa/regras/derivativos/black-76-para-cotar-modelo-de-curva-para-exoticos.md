---
type: Trading Rule
title: "Use Black-76 para cotar vanillas e um modelo de curva calibrado para exóticos"
description: "Black-76 é o padrão de cotação de caps, floors e swaptions, mas trata cada forward isoladamente. Para Bermudas, callables e produtos que dependem da forma da curva, use um modelo de arbitragem calibrado às vanillas."
tags: [black-76, caps, swaptions, modelos, calibracao]
x-wiki-asset-class: [renda-fixa]
x-wiki-trade-types: [cap-floor-collar, swaption]
x-wiki-book-section: "12, 15"
sources:
  - id: martellini2003
    resource: ../../fontes/martellini-2003-fixed-income-securities.md
    title: "Martellini, Priaulet & Priaulet (2003), seção 12, 15"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Use Black-76 para cotar vanillas e um modelo de curva calibrado para exóticos

> **Regra:**
> - **Vanillas** (caps, floors, swaptions europeias): Black-76 (ou vol normal / SABR) com a vol de mercado.
> - **Exóticos de juros** (Bermudas, callables, barrier caps, CMS spread): use um **modelo de curva** (Hull-White, HJM markoviano, LMM) **calibrado** às vols de Black das vanillas.
> - Produtos que dependem da **correlação** entre taxas precisam de vários fatores.

## Por que funciona
- O Black-76 se tornou o benchmark e é usado para calibrar os modelos de mercado.[^martellini2003]
- Os modelos de um fator fazem todas as taxas perfeitamente correlacionadas e erram produtos de spread de curva. Os modelos de arbitragem são preferidos pelos praticantes porque reproduzem a curva de hoje.

## Ressalvas
- Calibrar a caps **e** a swaptions ao mesmo tempo é difícil (hipóteses incompatíveis no Black).
- Com juros perto de zero, o Black lognormal falha. O mercado passou a usar vol normal. Veja o [comparativo de modelos de juros](../../modelos/comparativo-de-modelos-de-juros.md).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Caps, floors e collars](../../trades/cap-floor-collar.md), [Swaptions](../../trades/swaption.md)
<!-- /trades:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), seção 12, 15.
