---
type: Concept
title: "Distribuições derivadas da normal: qui-quadrado, t e F"
description: "As três distribuições que aparecem em quase todo teste: qui-quadrado (variâncias e aderência), t de Student (médias com variância estimada) e F (razão de variâncias, ANOVA e regressão)."
tags: [qui-quadrado, t-student, f, distribuicoes, inferencia]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Distribuições derivadas da normal: qui-quadrado, t e F

| Distribuição | Construção (Ross, 5.8) | Uso |
|---|---|---|
| **Qui-quadrado χ²ₙ** | soma de n normais padrão ao quadrado | intervalo para variância: `(n−1)S²/σ² ~ χ²ₙ₋₁`; testes de aderência e de independência |
| **t de Student tₙ** | `Z / √(χ²ₙ/n)` | média com σ desconhecido: `√n(X̄−μ)/S ~ tₙ₋₁`; coeficientes de regressão |
| **F(n, m)** | `(χ²ₙ/n)/(χ²ₘ/m)` | comparar duas variâncias; ANOVA; significância conjunta numa regressão |

**A t tem caudas mais grossas que a normal** e converge para ela quando os graus de liberdade crescem. Com 8 graus de liberdade, o quantil de 97,5% é 2,306 em vez de 1,96: é por isso que o intervalo do exemplo 7.3e é mais largo que o do 7.3a.[^ross]

**Em trading:**
- Testar se o retorno médio é diferente de zero com variância estimada: t.
- Comparar a volatilidade de dois regimes: F (exige normalidade; com caudas grossas, prefira testes robustos como o de Levene ou bootstrap).
- A t com poucos graus de liberdade (3 a 6) também serve como **modelo de retornos** com caudas grossas.

[^ross]: Ross (2009), seção 5.8.
