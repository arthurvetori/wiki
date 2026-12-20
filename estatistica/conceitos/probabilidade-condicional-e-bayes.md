---
type: Concept
title: "Probabilidade condicional e teorema de Bayes"
description: "Como atualizar uma probabilidade com informação nova. O exemplo do teste médico de Ross (99% de acerto, mas só 33% dos positivos estão doentes) é o mesmo problema de um backtest positivo quando boas estratégias são raras."
tags: [probabilidade, bayes, condicional, taxa-base, independencia]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Probabilidade condicional e teorema de Bayes

## Definições (Ross, cap. 3)
- **Condicional:** `P(E|F) = P(EF)/P(F)`.
- **Probabilidade total:** `P(E) = P(E|F)P(F) + P(E|Fᶜ)P(Fᶜ)`.
- **Bayes:** `P(F|E) = P(E|F)P(F) / [P(E|F)P(F) + P(E|Fᶜ)P(Fᶜ)]`.
- **Independência:** `P(EF) = P(E)P(F)`.

## O exemplo do teste de sangue (3.7d)
Um teste detecta a doença em 99% dos doentes e dá falso positivo em 1% dos sãos; 0,5% da população está doente. A probabilidade de estar doente dado um positivo é só **33%**: a cada 200 pessoas, 0,99 positivo verdadeiro para 1,99 falsos.[^ross]

## Tradução para trading
Troque "doente" por "estratégia com alfa verdadeiro" e "teste positivo" por "backtest significativo a 5%". Se só 5% das ideias testadas têm alfa e o teste tem poder de 50%:
`P(alfa | positivo) = 0,5·0,05 / (0,5·0,05 + 0,05·0,95) ≈ 34%`.
Dois terços das descobertas "significativas" seriam falsas. É o argumento de Harvey, Liu e Zhu em [trading quantitativo](../../trading-quantitativo/regras/pesquisa-e-backtest/exija-t-acima-de-3.md), e a base da [regra sobre p-valores](../regras/inferencia/p-valor-nao-e-probabilidade-da-hipotese.md).

Outros usos: atualizar a probabilidade de um regime (recessão, crise) com um indicador; combinar sinais (cuidado: só se multiplicam as razões de verossimilhança se os sinais forem condicionalmente independentes).

Implementação: `bayes_posterior` em [`estatistica.py`](../codigo/estatistica.py).

[^ross]: Ross (2009), seções 3.6–3.8, exemplo 3.7d.
