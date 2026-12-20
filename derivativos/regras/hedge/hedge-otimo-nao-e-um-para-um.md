---
type: Trading Rule
title: "O hedge ótimo não é 1:1: use a razão de mínima variância"
description: "Quando o ativo hedgeado não é exatamente o do futuro, a razão que minimiza a variância é ρσS/σF. Hedgear 1:1 deixa risco desnecessário; o risco de base sempre sobra."
tags: [hedge, minima-variancia, risco-de-base, cross-hedge]
x-wiki-asset-class: [derivativos-geral]
x-wiki-trade-types: [hedge-com-futuros, hedge-de-beta]
x-wiki-book-section: "3"
sources:
  - id: hull2022
    resource: ../../fontes/hull-2022-options-futures-derivatives.md
    title: "Hull (2022), seção 3"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# O hedge ótimo não é 1:1: use a razão de mínima variância

> **Regra:**
> 1. Estime `h* = ρσ_S/σ_F` com variações do **mesmo intervalo** do hedge (diárias para hedge curto).
> 2. Contratos = `h*·Q_A/Q_F`, com o ajuste de "tailing" pelo valor em vez da quantidade.
> 3. Para carteiras de ações, use o **beta** no lugar de `h*`.

## Evidência (Hull)
No hedge de querosene com futuros de heating oil, `h* = 0,78`: cerca de 37 contratos para 2 milhões de galões, não 48. Para uma carteira de ações com β = 1,5, o número de contratos é 1,5 vez maior que com β = 1.[^hull2022]

## Ressalvas
- A correlação e as volatilidades mudam com o tempo. Reestime.
- O **risco de base** continua: o hedge troca risco de preço por risco de base.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Hedge com futuros (curto ou comprado)](../../trades/hedge-com-futuros.md), [Hedge e ajuste de beta com futuros de índice](../../trades/hedge-de-beta.md)
<!-- /trades:auto -->

[^hull2022]: Hull (2022), seção 3.
