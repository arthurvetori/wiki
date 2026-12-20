---
type: Concept
title: "Estimação pontual: máxima verossimilhança, viés e erro quadrático"
description: "Como estimar parâmetros a partir dos dados (máxima verossimilhança), como julgar um estimador (viés, variância, erro quadrático médio) e o estimador bayesiano, que encolhe a estimativa na direção de uma crença prévia."
tags: [estimacao, maxima-verossimilhanca, vies, mse, bayes, shrinkage]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Estimação pontual: máxima verossimilhança, viés e erro quadrático

## Máxima verossimilhança (Ross, 7.2)
Escolher o parâmetro que torna os dados observados mais prováveis: maximizar `f(x₁,…,xₙ | θ)`.
- Bernoulli: p̂ = proporção de sucessos. Poisson: λ̂ = média. Normal: μ̂ = x̄ e σ̂² = Σ(xᵢ−x̄)²/n (divisor n, ligeiramente viesado).
- Em trading: calibrar GARCH, modelos de intensidade de default, distribuições de retornos (t de Student, por exemplo).

## Julgando um estimador (Ross, 7.7)
- **Viés:** `E[d] − θ`. **Erro quadrático médio:** `EQM = Var(d) + viés²`.
- Um estimador viesado com variância menor pode ter EQM menor. Exemplo do livro: para a uniforme (0, θ), o máximo amostral é viesado, mas um múltiplo dele tem EQM menor que o estimador não viesado ingênuo.
- **Combinar estimadores independentes não viesados:** pesos proporcionais ao inverso da variância minimizam a variância (exemplo 7.7b). É a lógica de combinar sinais.

## Estimador bayesiano (Ross, 7.8)
Com uma distribuição prévia para θ, a estimativa é a média da posterior. Para a média de uma normal com prévia normal, a estimativa é uma **média ponderada** entre a média prévia e a amostral, com pesos pelas precisões.[^ross]

**Em trading:** é o fundamento do **shrinkage**: encolher retornos esperados estimados na direção de um valor neutro (zero, a média do mercado, o equilíbrio de Black-Litterman), e encolher matrizes de covariância na direção de uma estrutura simples. Reduz o erro de estimação, que é o maior inimigo da otimização de carteiras ([regra](../regras/modelagem/encolha-estimativas-ruidosas.md)).

Implementação: `mle_normal`, `mle_poisson` em [`estatistica.py`](../codigo/estatistica.py).

[^ross]: Ross (2009), seções 7.2, 7.7 e 7.8.
