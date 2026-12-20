---
type: Trading Rule
title: "Não suponha normalidade nas caudas"
description: "A normal funciona no meio da distribuição e falha nas caudas: quedas de 5 desvios que a normal diz quase impossíveis acontecem algumas vezes por década. Meça risco de cauda com t de Student, dados históricos ou Chebyshev."
tags: [caudas-grossas, normal, var, risco]
x-wiki-asset-class: [estatistica]
x-wiki-trade-types: [estimacao-de-risco, simulacao-de-monte-carlo]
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
# Não suponha normalidade nas caudas

> **Regra:**
> 1. Use a normal para o centro (volatilidade, correlação), não para a cauda.
> 2. Para VaR e ES extremos, use distribuição empírica, t de Student com poucos graus de liberdade ou teoria de valores extremos.
> 3. Como verificação de sanidade, compare com o limite de Chebyshev: nenhuma distribuição tem mais de 1/k² da massa além de k desvios.

## Por que funciona
Pela normal, uma queda de 5 desvios ocorre com probabilidade ~3·10⁻⁷ por dia (uma vez a cada vários milhares de anos). Em índices de ações, quedas assim aconteceram várias vezes por século (1987, 2008, 2020). Mandelbrot (1963) e Cont (2001) documentam as caudas grossas.[^cont]

## Evidência
Chebyshev (Ross, 2.4) dá o pior caso: até 4% de probabilidade além de 5 desvios.[^ross] A realidade dos retornos diários fica entre a normal e esse limite. Veja [fatos estilizados](../../conceitos/fatos-estilizados-dos-retornos.md).

## Ressalvas
Com dados mensais ou anuais a normal funciona melhor (TCL). Distribuições com caudas grossas têm parâmetros difíceis de estimar com poucos eventos extremos.

[^ross]: Ross (2009), seções 2.4 e 5.5.
[^cont]: Cont (2001), *Quantitative Finance* 1(2); Mandelbrot (1963).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Aplicação: estimar VaR e risco de cauda](../../trades/estimacao-de-risco.md), [Aplicação: simulação de Monte Carlo](../../trades/simulacao-de-monte-carlo.md)
<!-- /trades:auto -->
