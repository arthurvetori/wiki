---
type: Trade Type
title: "Valor relativo em crédito"
description: "Comprar os créditos baratos e vender os caros dentro de EM (pela curva de rating, por câmbio fixo e outros critérios)."
tags: [credito, valor-relativo, rating]
x-wiki-asset-class: [em-credit]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Valor relativo em crédito

**O que é:** cestas long-short de créditos EM. O exemplo do livro: comprar os 5 países mais baratos em relação à **curva de rating** e vender os 5 mais caros, com caixa neutro.

## Regras que usam este trade

<!-- regras:auto -->
* [Câmbio fixo piora tudo: venda exportadores de petróleo com câmbio fixo](../regras/em-credit/peg-petroleo-short.md) - Créditos de petróleo com câmbio fixo (Bolívia, Iraque, Omã, e a Arábia Saudita) ficam para trás nas quedas do petróleo; são a melhor venda quando você está pessimista com o petróleo.
* [Valuation em crédito: curva de rating contra spread](../regras/em-credit/valuation-curva-de-rating.md) - Ajuste uma curva exponencial do spread contra o rating (outlooks como meio degrau): comprar os 5 mais baratos e vender os 5 mais caros gerou alfa; o spread EM HY contra US HY é amplo demais para operar.
<!-- /regras:auto -->
