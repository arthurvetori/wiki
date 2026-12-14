---
type: Trade Type
title: "Vendido em crédito EM"
description: "Vender bonds ou comprar proteção de CDS, apostando na abertura do spread."
tags: [credito, short, cds, protecao]
x-wiki-asset-class: [em-credit]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Vendido em crédito EM

**O que é:** **comprar proteção** de CDS ou vender bonds, apostando que o **spread vai abrir**.

## Momentos de venda no livro
- Países exuberantes ([Dalio](../regras/em-credit/selecao-credito-dalio.md)) quando chega um choque ou o preço perde a média de 200 dias.
- Exportadores de petróleo com câmbio fixo, se estiver pessimista com o petróleo.
- A correção depois do **1º rebaixamento abaixo de IG**.

## Regras que usam este trade

<!-- regras:auto -->
* [Agências de rating: ignore, exceto na perda ou no ganho de grau de investimento](../regras/em-credit/agencias-de-rating-ig.md) - Mudanças de rating já estão no preço; mas venda na correção depois do 1º rebaixamento abaixo de IG, compre 2 a 3 dias depois do 2º, compre depois do 1º upgrade para IG e realize no 2º.
* [Câmbio fixo piora tudo: venda exportadores de petróleo com câmbio fixo](../regras/em-credit/peg-petroleo-short.md) - Créditos de petróleo com câmbio fixo (Bolívia, Iraque, Omã, e a Arábia Saudita) ficam para trás nas quedas do petróleo; são a melhor venda quando você está pessimista com o petróleo.
* [Seleção de crédito à moda de Ray Dalio: exuberância e um gatilho](../regras/em-credit/selecao-credito-dalio.md) - Liste os países exuberantes (bolsa acima de 25% em 3 anos, fluxos acima de 12% do PIB, câmbio real mais de 10% acima, hiato acima de 2,5%) e venda só quando um choque mudar a narrativa ou o preço romper a média de 200 dias.
<!-- /regras:auto -->
