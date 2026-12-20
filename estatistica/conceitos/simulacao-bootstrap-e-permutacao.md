---
type: Concept
title: "Simulação, bootstrap e testes de permutação"
description: "Gerar números aleatórios e variáveis de qualquer distribuição, estimar a precisão de um estimador reamostrando os dados (bootstrap), testar hipóteses embaralhando rótulos (permutação) e decidir quantas simulações rodar."
tags: [simulacao, monte-carlo, bootstrap, permutacao, numeros-aleatorios]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
  - id: ext
    resource: ../fontes/referencias-estatistica-financeira.md
    title: "Referências de estatística financeira"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Simulação, bootstrap e testes de permutação

## Geração (Ross, 15.2, 15.5–15.6)
- Números pseudoaleatórios uniformes (gerador congruencial linear no livro; use geradores modernos como PCG64 do numpy).
- **Inversão:** se U é uniforme, `F⁻¹(U)` tem distribuição F. Exponencial: `−ln(U)/λ`.
- Discretas: comparar U com as probabilidades acumuladas.

## Bootstrap (15.3)
Para avaliar um estimador sem conhecer F, substitui-se F pela **distribuição empírica** (cada dado com probabilidade 1/n) e reamostra-se com reposição. Exemplo 15.3d: notas de 16 alunos, média 524,7; o bootstrap estima em 0,18 a chance de a média amostral ficar a menos de 5 pontos da média verdadeira e em 0,35 a menos de 10.[^ross] Origem: Efron (1979).[^efron]

## Testes de permutação (15.4)
Se H0 diz que os rótulos não importam (os dois grupos vêm da mesma distribuição), todas as atribuições de rótulos são igualmente prováveis. O p-valor é a fração das permutações com estatística tão extrema quanto a observada. Exato, sem supor normalidade.

## Quantas simulações (15.7)
Para estimar uma média com meia-largura h no IC 95%: `n ≈ (1,96·σ/h)²`, com σ estimado num piloto. Precisão 10 vezes maior custa 100 vezes mais simulações.

## Em trading
- **Monte Carlo** de carteiras, opções e cenários de risco ([aplicação](../trades/simulacao-de-monte-carlo.md)).
- **Bootstrap de retornos:** IC para Sharpe, drawdown e outras estatísticas sem fórmula. Para séries com dependência, use blocos ([regra](../regras/monitoramento-e-simulacao/bootstrap-preserve-a-dependencia.md)).
- **Permutação de sinais:** embaralhar o sinal no tempo e refazer o backtest dá a distribuição do resultado sob "o sinal não tem informação" ([regra](../regras/monitoramento-e-simulacao/teste-o-sinal-por-permutacao.md)).

Implementação: `bootstrap_prob_within`, `bootstrap_ci`, `stationary_bootstrap_sample`, `permutation_test_mean_diff`, `exact_permutation_test`, `mc_runs_needed` em [`estatistica.py`](../codigo/estatistica.py).

[^ross]: Ross (2009), cap. 15, exemplo 15.3d.
[^efron]: Efron (1979), *Annals of Statistics* 7(1).
