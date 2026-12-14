---
type: Trade Type
title: "Opções de FX"
description: "Expressar visões em FX com opções, principalmente quando a vol implícita está baixa."
tags: [opcoes, volatilidade, vol-implicita]
x-wiki-asset-class: [emfx]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Opções de FX

**O que é:** comprar **calls ou puts** de moeda em vez de posições à vista ou a termo.

## Quando usar (segundo o livro)
- Quando a **vol implícita está muito baixa** e é o motivo para ficar otimista com EMFX: opções baratas.
- No dia de uma **intervenção**, vender vol pode dar lucro (88% das intervenções suavizam a tendência). Os autores não testaram isso.

## Regras que usam este trade

<!-- regras:auto -->
* [Siga o PBOC pelo fixing do CNY](../regras/china/siga-o-pboc-fixing-cny.md) - Desvios do fixing do CNY em relação ao modelo do mercado (cerca de 10 bp em média móvel de 5 dias) costumam inverter a direção da moeda; em geral, opere a favor do PBOC.
* [Volatilidade é inimiga: vol baixa é boa para EMFX](../regras/emfx/volatilidade-inimiga.md) - Comprar EMFX com vol implícita no top 5% perde dinheiro; comprar com vol no piso ganha. Com vol baixa, expresse a visão otimista com opções.
<!-- /regras:auto -->
