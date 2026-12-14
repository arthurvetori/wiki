---
type: Trade Type
title: "Flattener (aposta no achatamento da curva)"
description: "Paga a ponta curta e recebe a longa (neutro em DV01); ganha quando a curva achata. É o payer para medrosos indo para o primeiro hike."
tags: [curva, 2s10s, 1s2s, dv01]
x-wiki-asset-class: [em-rates]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Flattener (aposta no achatamento da curva)

**O que é:** **paga a ponta curta** e **recebe a longa**, neutro em DV01. Ganha quando a curva **achata**.

## Quando usar (segundo o livro)
- 2s10s indo para o **primeiro hike**. Funciona melhor se os UST também estiverem se valorizando.
- 1s2s: **depois do último hike** (sobra pouco DV01 no swap de 1 ano até o primeiro corte, que vem em média ~10 meses depois).

## Riscos
- Funciona pior que o steepener (pelo mesmo motivo que o payer funciona pior que o receiver).

## Regras que usam este trade

<!-- regras:auto -->
* [Steepeners são receivers para medrosos; flatteners são payers para medrosos](../regras/em-rates/steepeners-e-flatteners.md) - O 2s10s abre (steepening) a partir de alguns meses antes do primeiro corte e fecha (flattening) indo para o primeiro hike; o 1s2s faz o contrário. Investidores limitados por caixa devem usar a ponta longa.
<!-- /regras:auto -->
