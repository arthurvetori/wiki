---
type: Trading Rule
title: "O p-valor não é a probabilidade de a estratégia ser falsa"
description: "O p-valor é a chance de um resultado tão bom se a estratégia não tivesse valor. A probabilidade de a estratégia ter valor depende também de quão raras são as boas ideias e de quantas foram testadas."
tags: [p-valor, bayes, multiplos-testes, taxa-base]
x-wiki-asset-class: [estatistica]
x-wiki-trade-types: [teste-de-estrategia, comparacao-de-estrategias, teste-de-aleatoriedade, classificacao-de-sinais]
sources:
  - id: ross2009
    resource: ../../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
  - id: ext
    resource: ../../fontes/referencias-estatistica-financeira.md
    title: "Referências de estatística financeira"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# O p-valor não é a probabilidade de a estratégia ser falsa

> **Regra:**
> 1. Leia p = 0,03 como "se a estratégia não tivesse valor, um resultado assim apareceria 3% das vezes", não como "97% de chance de funcionar".
> 2. Estime a **taxa base** (quantas ideias como esta costumam funcionar) e combine com o poder do teste pela fórmula de Bayes.
> 3. Se testou N variantes, corrija (Bonferroni: α/N; ou bootstrap do melhor modelo, como o teste de White).

## Por que funciona
Ross define o p-valor sob H0 (seção 8.3) e mostra, no exemplo 3.7d, que um teste com 99% de acerto gera apenas 33% de positivos verdadeiros quando a condição é rara.[^ross] O backtest é esse teste; boas estratégias são raras.

## Exemplo
Taxa base de 5%, poder de 50%, α = 5%: `P(alfa | significativo) = 0,025/(0,025 + 0,0475) ≈ 34%`. Com 20 variantes testadas e a melhor relatada, a chance de pelo menos uma ser significativa por acaso é `1 − 0,95²⁰ ≈ 64%`.

## Ressalvas
A taxa base é subjetiva. O ponto não é o número exato, e sim que **significância sozinha não basta**. White (2000) propõe o "reality check", que testa o melhor modelo levando em conta todos os testados.[^white]

[^ross]: Ross (2009), seção 8.3 e exemplo 3.7d.
[^white]: White (2000), *Econometrica* 68(5).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Aplicação: testar se uma estratégia ganha dinheiro](../../trades/teste-de-estrategia.md), [Aplicação: comparar estratégias, gestores ou regimes](../../trades/comparacao-de-estrategias.md), [Aplicação: testar se há padrão (ou se é ruído)](../../trades/teste-de-aleatoriedade.md), [Aplicação: classificar sinais com regressão logística](../../trades/classificacao-de-sinais.md)
<!-- /trades:auto -->
