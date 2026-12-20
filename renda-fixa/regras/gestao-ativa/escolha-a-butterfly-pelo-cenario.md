---
type: Trading Rule
title: "Escolha a butterfly (ou o barbell) pelo cenário de curva, não só pela convexidade"
description: "Butterflies cash e $duration-neutras ganham com choques paralelos grandes (convexidade), mas o resultado é dominado pelos movimentos de inclinação e curvatura. Monte o tipo de butterfly que ganha no cenário que você espera."
tags: [butterfly, barbell, bullet, convexidade, cenarios]
x-wiki-asset-class: [renda-fixa]
x-wiki-trade-types: [butterfly-de-curva, barbell-e-bullet]
x-wiki-book-section: "8.1.3-8.1.4"
sources:
  - id: martellini2003
    resource: ../../fontes/martellini-2003-fixed-income-securities.md
    title: "Martellini, Priaulet & Priaulet (2003), seção 8.1.3-8.1.4"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Escolha a butterfly (ou o barbell) pelo cenário de curva, não só pela convexidade

> **Regra:**
> 1. Defina o cenário de curva: nível, inclinação e curvatura.
> 2. Escolha o tipo de butterfly (pesos e se é ou não cash-neutral) que **ganha nesse cenário**.
> 3. Meça o risco com as **$durations de nível, inclinação e curvatura** (Nelson-Siegel), não só com $duration e convexidade.
> 4. Rode uma **análise de cenários** para ver o pior caso se você errar.

## Por que funciona
- Barbell tem mais convexidade que bullet de mesma duration. Logo, a butterfly "longa nas asas" ganha com choques paralelos grandes.[^martellini2003]
- Mas, segundo os autores, é complexo saber em que condições exatas uma butterfly ganha ou perde quando todos os movimentos da curva são considerados. A convexidade "paga" yield, e um achatamento no miolo pode dominar o resultado.

## Ressalvas
- A convexidade tem preço: o barbell costuma render **menos** (carry negativo da butterfly longa nas asas).
- Os pesos por $duration não neutralizam o beta da inclinação ao nível. Veja [Pese trades de curva por beta](../../../macro-trading/regras/curva/pese-curva-por-beta.md).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Butterfly de curva (barbell contra bullet)](../../trades/butterfly-de-curva.md), [Barbell, bullet e ladder](../../trades/barbell-e-bullet.md)
<!-- /trades:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), seção 8.1.3-8.1.4.
