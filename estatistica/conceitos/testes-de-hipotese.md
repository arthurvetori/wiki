---
type: Concept
title: "Testes de hipótese: significância, p-valor e poder"
description: "A lógica dos testes (H0, H1, erros tipo I e II), o p-valor, o poder e o tamanho de amostra, e os testes clássicos para médias, variâncias e proporções."
tags: [teste-de-hipotese, p-valor, poder, erro-tipo-i, tamanho-de-amostra]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Testes de hipótese: significância, p-valor e poder

## Lógica (Ross, 8.1–8.2)
- **H0** (nula) é a hipótese que só se rejeita com evidência forte; **H1** é a alternativa que se quer demonstrar. Ross insiste: a afirmação que se quer provar vai em H1 (exemplo 8.3f, o fabricante que alega menos nicotina).
- **Erro tipo I:** rejeitar H0 verdadeira (probabilidade α, o nível de significância).
- **Erro tipo II:** aceitar H0 falsa (probabilidade β). **Poder** = 1 − β.
- **p-valor:** probabilidade, **supondo H0 verdadeira**, de observar uma estatística tão extrema quanto a observada. Rejeita-se H0 se p ≤ α.

## Exemplo (8.3a–b)
Sinal com ruído σ = 2, cinco leituras, H0: μ = 8. Com média 9,5, a estatística é `√5·1,5/2 = 1,68`: aceita a 5% (1,68 < 1,96), rejeitaria a 10%. Com média 8,5, o p-valor é 0,576.[^ross]

## Testes clássicos (cap. 8)
| Situação | Teste |
|---|---|
| média, σ conhecido | z |
| média, σ desconhecido | t com n−1 graus |
| duas médias, amostras independentes | t de duas amostras (variâncias iguais) ou aproximação com variâncias diferentes |
| duas médias, dados pareados | t nas diferenças |
| variância | qui-quadrado; duas variâncias: F |
| proporção | binomial exata ou aproximação normal |
| média de Poisson | Poisson exata |

## Poder e tamanho de amostra (8.3)
Para detectar uma diferença δ com poder 1−β: `n ≈ ((z_{α/2} + z_β)·σ/δ)²`. Em trading, isso dá quantos anos são precisos para distinguir um Sharpe de zero ([regra](../regras/inferencia/calcule-o-poder-antes-de-testar.md)).

Implementação: `z_test`, `z_test_power`, `sample_size_for_mean`, `years_to_detect_sharpe` em [`estatistica.py`](../codigo/estatistica.py).

[^ross]: Ross (2009), seções 8.1–8.7.
