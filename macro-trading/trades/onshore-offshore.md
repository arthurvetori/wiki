---
type: Trade Type
title: "Spread onshore/offshore"
description: "Arbitrar a diferença entre os preços da moeda dentro e fora do país (CNY/CNH, ROFEX/NDF de ARS) quando há controles de capital."
tags: [controle-de-capital, ndf, cnh, rofex, arbitragem]
x-wiki-asset-class: [emfx]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Spread onshore/offshore

**O que é:** quando há controles de capital, o **USD preso no país vale menos** que o USD fora dele. O trade aposta na diferença entre o mercado **onshore** (por exemplo, CNY ou ROFEX) e o **offshore** (CNH, NDF).

## Exemplos do livro
- **Argentina 2015:** o governo segurou o futuro onshore (ROFEX) enquanto o NDF offshore disparava. Arbitragem: **comprar USD onshore e vender offshore**.
- **CNH contra CNY:** o CNH enfraquece mais nas quedas. Um CNH 12 meses mais de 5% mais fraco que o spot marcou o fim das altas.

## Regras que usam este trade

<!-- regras:auto -->
* [Controle de capital e FMI](../regras/emfx-eventos/controle-de-capital-e-fmi.md) - Controles leves quase não funcionam; com controles severos, pare de operar a direção e opere o spread onshore/offshore; o FMI estabiliza o FX só cerca de 25 dias a 3 meses depois.
<!-- /regras:auto -->
