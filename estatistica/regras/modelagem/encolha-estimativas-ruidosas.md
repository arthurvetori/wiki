---
type: Trading Rule
title: "Encolha estimativas ruidosas na direção de uma referência"
description: "Retornos esperados, betas e covariâncias estimados são ruidosos; otimizadores amplificam o ruído. Combine a estimativa com uma referência (zero, a média, o equilíbrio), com peso pela precisão."
tags: [shrinkage, bayes, estimacao, otimizacao-de-carteira]
x-wiki-asset-class: [estatistica]
x-wiki-trade-types: [hedge-por-regressao, classificacao-de-sinais, estimacao-de-risco]
sources:
  - id: ross2009
    resource: ../../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Encolha estimativas ruidosas na direção de uma referência

> **Regra:**
> 1. Não use retornos médios históricos diretamente num otimizador.
> 2. Combine cada estimativa com uma referência: `estimativa final = w·amostral + (1−w)·referência`, com w maior quando a amostra é mais precisa.
> 3. Para covariâncias com muitos ativos, encolha na direção de uma estrutura simples (correlação constante, modelo de fator).

## Por que funciona
O estimador bayesiano da média de uma normal com prévia normal é exatamente uma média ponderada entre a média prévia e a amostral, com pesos pelas precisões (Ross, 7.8). E o erro quadrático médio (7.7) mostra que um pouco de viés pode valer a pena se reduz muito a variância.[^ross]

## Exemplo
Retorno médio estimado de 12% ao ano com erro-padrão de 6% (10 anos, σ = 20%); referência de 5% com incerteza de 3%. Pesos pela precisão: 1/36 e 1/9 → w = 0,2. Estimativa encolhida: `0,2·12% + 0,8·5% = 6,4%`.

## Ressalvas
A escolha da referência importa e é subjetiva. Encolher demais apaga sinais verdadeiros; a dose certa sai da precisão relativa, não de preferência.

[^ross]: Ross (2009), seções 7.7 e 7.8.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Aplicação: hedge e beta por regressão](../../trades/hedge-por-regressao.md), [Aplicação: classificar sinais com regressão logística](../../trades/classificacao-de-sinais.md), [Aplicação: estimar VaR e risco de cauda](../../trades/estimacao-de-risco.md)
<!-- /trades:auto -->
