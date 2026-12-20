---
type: Trading Rule
title: "Cuidado com o hedger que vira especulador"
description: "Muitos desastres começaram com hedgers que, depois de ganhar, passaram a apostar. Meça o hedge contra a exposição que ele cobre e alarme quando a posição em derivativos passar dela."
tags: [especulacao, hedge, governanca, desastres]
x-wiki-asset-class: [derivativos-geral]
x-wiki-trade-types: [hedge-com-futuros]
x-wiki-book-section: "1, 37"
sources:
  - id: hull2022
    resource: ../../fontes/hull-2022-options-futures-derivatives.md
    title: "Hull (2022), seção 1, 37"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Cuidado com o hedger que vira especulador

> **Regra:** para cada posição de "hedge", mantenha registrada a **exposição** que ela cobre. Se o nocional ou o delta dos derivativos passar da exposição, ou ela mudar de sinal, isso é **especulação** e deve passar pelas aprovações e limites de especulação.

## Por que funciona
Hull insiste desde o cap. 1: os derivativos servem para **hedge, especulação ou arbitragem**, e a mesma ferramenta faz as três coisas. Os casos do cap. 37 mostram hedgers e arbitradores que passaram a especular sem controle.[^hull2022]

## Ressalvas
- Hedges dinâmicos (opções, rolagens) mudam de tamanho naturalmente. Defina tolerâncias, e não igualdade exata.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Hedge com futuros (curto ou comprado)](../../trades/hedge-com-futuros.md)
<!-- /trades:auto -->

[^hull2022]: Hull (2022), seção 1, 37.
