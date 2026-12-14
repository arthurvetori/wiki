---
type: Trade Type
title: "Overweight em duration (EM rates)"
description: "Ficar com duration acima do benchmark em juros locais EM, normalmente alinhado à visão sobre os juros americanos."
tags: [duration, benchmark, ust]
x-wiki-asset-class: [em-rates]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Overweight em duration (EM rates)

**O que é:** para investidores com benchmark (por exemplo, o GBI-EM), carregar **mais duration** que o índice, com bonds ou receivers.

## Quando usar (segundo o livro)
- Quando estiver **otimista com os Treasuries**: juros EM têm beta positivo aos UST.
- **Não** corte duration só porque o VIX está subindo. Corte só em choques de risco extremos.
- Para investidores limitados por caixa, a duration rende mais na ponta longa, mesmo com steepening.

## Regras que usam este trade

<!-- regras:auto -->
* [Aversão a risco quase não afeta juros EM](../regras/macro-global/aversao-risco-juros-em.md) - Evite risco cambial EM quando o VIX sobe, mas mantenha a duration EM alinhada à visão de juros americanos; só corte em choques de risco extremos.
* [Otimista com Treasuries: juros EM superam crédito EM](../regras/macro-global/ust-bull-juros-em-vs-credito.md) - Juros locais EM têm beta positivo aos Treasuries e o crédito EM (em spread) tem beta negativo; alinhe a duration EM à visão de juros americanos.
<!-- /regras:auto -->
