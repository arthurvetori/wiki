---
type: Trading Rule
title: "Hedge com futuro de título: dimensione pelo CTD e acompanhe a troca de CTD"
description: "O futuro se comporta como o título mais barato de entregar, ajustado pelo fator de conversão. Calcule a quantidade de contratos pela $duration do CTD / CF e reveja quando o CTD muda."
tags: [futuros, ctd, hedge, fator-de-conversao, basis]
x-wiki-asset-class: [renda-fixa]
x-wiki-trade-types: [cash-and-carry]
x-wiki-book-section: "11.4, 11.6.4"
sources:
  - id: martellini2003
    resource: ../../fontes/martellini-2003-fixed-income-securities.md
    title: "Martellini, Priaulet & Priaulet (2003), seção 11.4, 11.6.4"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Hedge com futuro de título: dimensione pelo CTD e acompanhe a troca de CTD

> **Regra:**
> 1. Identifique o **CTD** (maior repo implícito).
> 2. Número de contratos ≈ `−$Dur_carteira / ($Dur_CTD / CF_CTD)`.
> 3. Reveja o hedge quando as taxas mudam o suficiente para **trocar o CTD**.

## Por que funciona
O vendedor do futuro entrega o título mais barato. Assim, o preço do futuro acompanha o do CTD dividido pelo seu fator de conversão.[^martellini2003]

## Ressalvas
- O fator de conversão é imperfeito. Com taxas longe do cupom nocional, o CTD tende a ser o de maior ou menor duration, e a troca muda a sensibilidade do futuro.
- O futuro carrega a **opção de entrega** do vendedor: o comprador do futuro está, implicitamente, vendido nessa opção.
- Risco de base: a carteira não é o CTD.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Cash-and-carry e basis de futuros de títulos](../../trades/cash-and-carry.md)
<!-- /trades:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), seção 11.4, 11.6.4.
