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
* [Confie na direção do prêmio de prazo, não no nível](../regras/curva/compare-modelos-de-term-premium.md) - As estimativas de prêmio de prazo (ACM, Kim-Wright, pesquisas) divergem no nível, mas concordam na direção. Use várias, olhe a variação e o desvio contra a própria história, e não opere um número isolado.
* [Curva inclinada paga para ficar na ponta longa](../regras/curva/curva-inclinada-paga-ponta-longa.md) - Quanto mais inclinada a curva, maior o excesso de retorno esperado da ponta longa: o carry e o roll-down não são devolvidos pelo preço, em média. Mas o prêmio some em choques de inflação.
* [Nível e inclinação são os preditores robustos do prêmio](../regras/curva/preditores-robustos-nivel-inclinacao.md) - Para estimar o retorno extra esperado da duration, fique com sinais simples: inclinação da curva e nível do yield em relação à inflação de tendência. Modelos de muitos fatores costumam ser ilusão estatística.
* [Otimista com Treasuries: juros EM superam crédito EM](../regras/macro-global/ust-bull-juros-em-vs-credito.md) - Juros locais EM têm beta positivo aos Treasuries e o crédito EM (em spread) tem beta negativo; alinhe a duration EM à visão de juros americanos.
<!-- /regras:auto -->
