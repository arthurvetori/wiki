---
type: Trading Rule
title: "Não use vol local pura para produtos que dependem do smile forward"
description: "A vol local fita as vanillas de hoje, mas prevê um smile futuro achatado demais. Forward starts, cliquets e opções compostas ficam mal precificados; use vol estocástica ou LSV."
tags: [vol-local, smile-forward, cliquet, forward-start, risco-de-modelo]
x-wiki-asset-class: [opcoes-geral, opcoes-fx]
x-wiki-trade-types: [barreiras-e-touch, variance-swap]
x-wiki-book-section: "6.1"
sources:
  - id: clark2011
    resource: ../../fontes/clark-2011-fx-option-pricing.md
    title: "Clark (2011), seção 6.1"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Não use vol local pura para produtos que dependem do smile forward

> **Regra:** se o payoff depende de como o smile vai estar **no futuro** (forward start, cliquet, compostas, opções sobre vol), não confie em vol local pura. Use [Heston](../../modelos/heston.md) ou [LSV](../../modelos/lsv.md) com o smile forward conferido.

## Por que funciona
Clark (seção 6.1): a vol local é barata e fita as vanillas, mas **subestima o smile e o skew forward**. Por isso é um candidato ruim para modelos feitos para casar com preços de exóticos. Além disso, a vol realizada de qualquer par de moedas está longe de ser constante.[^clark2011]

## Ressalvas
- A vol estocástica tem os seus problemas: asas curtas e Feller. Veja o [comparativo](../../modelos/comparativo-de-modelos.md).
- Para europeias simples, a vol local é ótima: fita por construção.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Barreiras, digitais e touch](../../trades/barreiras-e-touch.md), [Variance swap e contratos de volatilidade](../../trades/variance-swap.md)
<!-- /trades:auto -->

[^clark2011]: Clark (2011), seção 6.1.
