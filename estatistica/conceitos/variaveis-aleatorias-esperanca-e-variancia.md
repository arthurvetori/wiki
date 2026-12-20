---
type: Concept
title: "Variáveis aleatórias: esperança, variância e covariância"
description: "As propriedades que sustentam a teoria de carteiras: esperança é linear, a variância de uma soma depende das covariâncias, e a lei dos grandes números explica por que muitas apostas pequenas convergem."
tags: [esperanca, variancia, covariancia, diversificacao, lei-dos-grandes-numeros]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Variáveis aleatórias: esperança, variância e covariância

## Propriedades (Ross, cap. 4)
- `E[aX + b] = aE[X] + b` e `E[ΣXᵢ] = ΣE[Xᵢ]`, **mesmo com dependência**.
- `Var(X) = E[X²] − (E[X])²`; `Var(aX + b) = a²Var(X)`.
- `Var(ΣXᵢ) = ΣVar(Xᵢ) + 2Σ_{i<j} Cov(Xᵢ, Xⱼ)`.
- `Corr(X,Y) = Cov(X,Y)/(σₓσ_y)`.
- Função geradora de momentos `φ(t) = E[e^{tX}]`: a derivada n em 0 dá o momento n; identifica a distribuição.
- **Lei fraca dos grandes números:** a média de n variáveis IID converge para a esperança.

## Consequências para carteiras
- **Diversificação:** com n ativos de mesma volatilidade σ e correlação ρ, pesos iguais, a variância da carteira é `σ²(ρ + (1−ρ)/n)`. Quando n cresce, sobra `ρσ²`: a correlação define o piso do risco ([regra](../regras/modelagem/diversificacao-e-limitada-pela-correlacao.md)).
- **Retorno esperado de uma carteira** é a média ponderada dos retornos esperados, sempre. O risco não.
- **Muitas apostas pequenas:** pela lei dos grandes números, o resultado médio de muitas apostas independentes com esperança positiva converge; é a base da [lei fundamental da gestão ativa](../../trading-quantitativo/conceitos/lei-fundamental-da-gestao-ativa.md).

O exemplo 4.3e do livro modela as variações diárias de uma ação como IID com uma distribuição discreta e calcula a probabilidade de uma sequência de três dias multiplicando as probabilidades, o que só vale por causa da independência.[^ross]

Implementação: `var_of_sum` em [`estatistica.py`](../codigo/estatistica.py).

[^ross]: Ross (2009), cap. 4 (seções 4.4–4.9).
