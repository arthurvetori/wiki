---
type: Trade Type
title: "Hedge com Treasuries pagos"
description: "Pagar juros americanos para proteger receivers EM na ponta longa; só funciona em regime calmo com EMFX estável."
tags: [hedge, ust, ponta-longa, texas-hedge]
x-wiki-asset-class: [em-rates]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Hedge com Treasuries pagos

**O que é:** **pagar** UST ou swaps americanos contra **receivers** na ponta longa EM, para neutralizar o componente de juros globais.

## Quando funciona (segundo o livro)
- Em **regimes calmos** dos UST, com **EMFX estável ou se valorizando**.
- **Não funciona** em vendas violentas com USD forte: vira um **"Texas hedge"**, que aumenta o risco (o México em 2013).

## Regras que usam este trade

<!-- regras:auto -->
* [Treasuries e a ponta longa EM: dois regimes](../regras/em-rates/ust-e-ponta-longa-em.md) - Numa venda violenta de UST, pague todas as pontas longas EM. Em regime calmo, mantenha os receivers locais e use UST pagos como hedge, mas só com EMFX estável.
<!-- /regras:auto -->
