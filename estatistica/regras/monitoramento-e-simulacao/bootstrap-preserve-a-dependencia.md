---
type: Trading Rule
title: "No bootstrap de retornos, reamostre blocos"
description: "O bootstrap comum embaralha os dias e destrói o agrupamento de volatilidade e a autocorrelação, subestimando drawdowns e o erro de estatísticas. Reamostre blocos de dias consecutivos."
tags: [bootstrap, blocos, dependencia, drawdown]
x-wiki-asset-class: [estatistica]
x-wiki-trade-types: [simulacao-de-monte-carlo, teste-de-estrategia]
sources:
  - id: ross2009
    resource: ../../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
  - id: ext
    resource: ../../fontes/referencias-estatistica-financeira.md
    title: "Referências de estatística financeira"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# No bootstrap de retornos, reamostre blocos

> **Regra:**
> 1. Para séries financeiras, use **bootstrap em blocos** (blocos fixos ou o estacionário, de tamanho aleatório).
> 2. Escolha o tamanho médio do bloco maior que o horizonte da dependência (por exemplo, 20 dias para volatilidade).
> 3. Compare com o bootstrap IID: se os resultados mudam muito, a dependência importa.

## Por que funciona
O bootstrap de Ross (15.3) e de Efron (1979) supõe observações independentes.[^ross] Retornos não são: dias voláteis vêm juntos. Embaralhá-los espalha as perdas e gera drawdowns simulados menores que os reais. O bootstrap estacionário de Politis e Romano (1994) reamostra blocos contíguos de tamanho geométrico, preservando a dependência de curto prazo.[^pr]

## Exemplo
Para a distribuição do drawdown máximo de uma estratégia de tendência, o bootstrap IID costuma dar drawdowns bem menores que o em blocos, porque as sequências de perdas são quebradas. A função `stationary_bootstrap_sample` em [`estatistica.py`](../../codigo/estatistica.py) implementa a versão estacionária.

## Ressalvas
Nenhum bootstrap cria eventos que não estão na amostra: se o período não teve crise, a simulação também não terá.

[^ross]: Ross (2009), seção 15.3.
[^pr]: Politis e Romano (1994), *Journal of the American Statistical Association* 89(428).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Aplicação: simulação de Monte Carlo](../../trades/simulacao-de-monte-carlo.md), [Aplicação: testar se uma estratégia ganha dinheiro](../../trades/teste-de-estrategia.md)
<!-- /trades:auto -->
