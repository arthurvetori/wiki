---
type: Concept
title: "Análise de variância (ANOVA)"
description: "Testar se várias médias são iguais ao mesmo tempo, com um ou dois fatores. Evita a armadilha de comparar todos os pares com testes t separados."
tags: [anova, comparacao-de-medias, teste-f, multiplas-comparacoes]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Análise de variância (ANOVA)

## Um fator (Ross, 10.3)
m grupos com n observações cada. Compara a variação **entre** grupos com a variação **dentro** dos grupos:
`F = [Σ n(x̄ᵢ − x̄)²/(m−1)] / [ΣΣ(xᵢⱼ − x̄ᵢ)²/(nm − m)]`, que sob H0 (todas as médias iguais) segue F(m−1, nm−m).

## Dois fatores (10.4–10.6)
Separa o efeito de dois fatores (por exemplo, estratégia e regime de mercado) e testa a **interação**: a estratégia A pode ser melhor que B só em alta volatilidade.

## Por que não vários testes t
Com 5 estratégias há 10 pares. Testando cada par a 5%, a chance de pelo menos um falso positivo passa de 40%. A ANOVA faz um único teste de nível α. Se rejeitar, comparações múltiplas com correção (Ross apresenta intervalos simultâneos) dizem quais diferem.

## Em trading
- Comparar o retorno médio de várias versões de uma estratégia ou de vários gestores.
- Testar efeitos de calendário (dia da semana, mês) sobre retornos.
- **Cuidado:** a ANOVA supõe normalidade, variâncias iguais e independência. Retornos de estratégias diferentes no mesmo período são **correlacionados**; nesse caso, compare as diferenças pareadas ou use regressão com erros robustos.

Fonte: Ross (2009), cap. 10.[^ross]

[^ross]: Ross (2009), cap. 10.
