---
type: Trading Rule
title: "A diversificação é limitada pela correlação média"
description: "Com n posições de mesma volatilidade e correlação ρ, o risco da carteira tende a σ√ρ quando n cresce. Acrescentar posições correlacionadas quase não reduz risco; procure fontes independentes."
tags: [diversificacao, correlacao, variancia-da-soma, carteira]
x-wiki-asset-class: [estatistica]
x-wiki-trade-types: [estimacao-de-risco, simulacao-de-monte-carlo]
sources:
  - id: ross2009
    resource: ../../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# A diversificação é limitada pela correlação média

> **Regra:**
> 1. Avalie a diversificação pela **correlação média** entre as posições, não pelo número delas.
> 2. Com ρ = 0,3, a partir de umas 20 posições o risco quase não cai mais; o piso é ~55% do risco de uma posição.
> 3. Em crises a correlação sobe: estime o risco também com a correlação de estresse.

## Por que funciona
`Var(ΣXᵢ) = ΣVar(Xᵢ) + 2ΣCov(Xᵢ,Xⱼ)` (Ross, 4.7). Com pesos iguais 1/n: `σ²_carteira = σ²(ρ + (1−ρ)/n)`. O termo idiossincrático some com n; o comum fica.[^ross]

## Exemplo
| n | ρ = 0 | ρ = 0,3 | ρ = 0,6 |
|---|---|---|---|
| 1 | 100% | 100% | 100% |
| 10 | 32% | 61% | 80% |
| 100 | 10% | 55% | 78% |
(risco da carteira como % do risco de uma posição.) Calculado com `var_of_sum` em [`estatistica.py`](../../codigo/estatistica.py).

## Ressalvas
Correlação mede só dependência linear; em quedas, a dependência nas caudas é maior que a correlação média sugere. É a mesma lógica da amplitude na [lei fundamental](../../../trading-quantitativo/conceitos/lei-fundamental-da-gestao-ativa.md).

[^ross]: Ross (2009), seção 4.7.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Aplicação: estimar VaR e risco de cauda](../../trades/estimacao-de-risco.md), [Aplicação: simulação de Monte Carlo](../../trades/simulacao-de-monte-carlo.md)
<!-- /trades:auto -->
