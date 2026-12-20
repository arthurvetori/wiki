---
type: Concept
title: "Estatística descritiva: média, mediana, desvio, percentis e Chebyshev"
description: "Como resumir um conjunto de dados (retornos, P&L, spreads): medidas de centro, de dispersão e de posição, a desigualdade de Chebyshev, que vale para qualquer distribuição, e a correlação amostral."
tags: [descritiva, media, mediana, desvio-padrao, percentis, chebyshev, correlacao]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Estatística descritiva: média, mediana, desvio, percentis e Chebyshev

## Medidas
| Medida | Definição | Em trading |
|---|---|---|
| Média amostral x̄ | soma / n | retorno médio; muito sensível a outliers |
| Mediana | valor do meio | retorno "típico"; em estratégias de cauda negativa fica acima da média |
| Desvio-padrão s | `√(Σ(xᵢ−x̄)²/(n−1))` | volatilidade |
| Percentis e quartis | valor abaixo do qual está p% dos dados | VaR histórico é um percentil |
| Box plot | quartis, mediana e extremos | comparar distribuições de P&L entre estratégias |

## Desigualdade de Chebyshev (Ross, 2.4)
Para **qualquer** conjunto de dados, pelo menos `1 − 1/k²` dos valores estão a menos de k desvios-padrão da média. Com k = 1,5, pelo menos 55,6%; no exemplo do livro, 90% dos dados reais estavam nesse intervalo.[^ross] A versão **unilateral** diz que no máximo `1/(1+k²)` dos dados excedem a média em k desvios.

Em risco: Chebyshev dá um **limite sem supor normalidade**. Com k = 3, no máximo 11% dos dados estão além de 3 desvios (a normal diz 0,27%). Para retornos de caudas grossas, a verdade fica entre os dois.

## Correlação amostral (Ross, 2.6)
`r = Σ(xᵢ−x̄)(yᵢ−ȳ) / ((n−1)·sₓ·s_y)`, entre −1 e 1. Mede **associação linear**; não implica causa, e pode ser alta entre duas séries com tendência sem relação nenhuma ([regra](../regras/modelagem/nao-regrida-precos-em-precos.md)).

Implementação: `chebyshev_min_fraction`, `one_sided_chebyshev_max_fraction` em [`estatistica.py`](../codigo/estatistica.py).

[^ross]: Ross (2009), cap. 2 (seções 2.3–2.6).
