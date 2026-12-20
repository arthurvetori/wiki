---
type: Concept
title: "Intervalos de confiança"
description: "Intervalos para média (σ conhecido ou não), diferença de médias, variância e proporções. O exemplo do sinal de Ross mostra como estimar σ alarga o intervalo; em trading, mostra quão pouco sabemos sobre o retorno médio."
tags: [intervalo-de-confianca, t-student, proporcao, inferencia]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Intervalos de confiança

## Fórmulas (Ross, 7.3–7.6)
| Parâmetro | Intervalo 100(1−α)% |
|---|---|
| média, σ conhecido | `x̄ ± z_{α/2}·σ/√n` |
| média, σ desconhecido | `x̄ ± t_{α/2,n−1}·s/√n` |
| unilateral | `(x̄ − z_α·σ/√n, ∞)` |
| variância | `((n−1)s²/χ²_{α/2,n−1}, (n−1)s²/χ²_{1−α/2,n−1})` |
| diferença de médias | `x̄ − ȳ ± t·s_p·√(1/n + 1/m)` (variâncias iguais) |
| proporção | `p̂ ± z_{α/2}·√(p̂(1−p̂)/n)` |

## O exemplo do sinal
Nove leituras de um sinal com ruído normal: 5; 8,5; 12; 15; 7; 9; 7,5; 6,5; 10,5. Média 9.
- Com σ = 2 conhecido: IC 95% = (7,69; 10,31). Unilateral: (7,90; ∞).
- Com σ estimado (s = 3,08) e t₈ = 2,306: IC 95% = (6,63; 11,37), bem mais largo.[^ross]

## Interpretação correta
"95% de confiança" quer dizer: o **procedimento** acerta em 95% das amostras. Não quer dizer que há 95% de probabilidade de o parâmetro estar neste intervalo específico (isso é uma afirmação bayesiana).

## Em trading
- **Taxa de acerto:** 55 vitórias em 100 trades dá IC 95% de (45%, 65%): não dá para afirmar que é maior que 50%.
- **Retorno médio e Sharpe:** os intervalos são largos; veja a [regra](../regras/inferencia/retorno-medio-se-estima-mal.md).
- **Volatilidade** se estima muito melhor que a média: o intervalo da variância encolhe com n e com dados de frequência maior.

Implementação: `z_interval`, `t_interval` em [`estatistica.py`](../codigo/estatistica.py).

[^ross]: Ross (2009), exemplos 7.3a, 7.3b e 7.3e.
