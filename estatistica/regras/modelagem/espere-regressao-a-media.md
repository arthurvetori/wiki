---
type: Trading Rule
title: "Espere regressão à média nos extremos"
description: "O gestor do ano, o fundo campeão e o beta mais alto tendem a ficar menos extremos na medição seguinte, porque parte do resultado era ruído. Desconte os extremos antes de decidir."
tags: [regressao-a-media, selecao, ruido, galton]
x-wiki-asset-class: [estatistica]
x-wiki-trade-types: [comparacao-de-estrategias, hedge-por-regressao]
sources:
  - id: ross2009
    resource: ../../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Espere regressão à média nos extremos

> **Regra:**
> 1. Ao escolher pelo melhor desempenho passado, espere um resultado futuro **mais perto da média**.
> 2. Quanto maior a parte de ruído na medição (períodos curtos, alta volatilidade), maior o desconto.
> 3. Não interprete a volta à média como "o gestor piorou" ou "a estratégia quebrou" sem outra evidência.

## Por que funciona
Galton (Ross, exemplo 9.4c): filhos de pais muito altos são altos, mas menos que os pais. Se a medida é `verdadeiro + ruído`, os extremos observados tendem a ter ruído extremo, que não se repete. O coeficiente da regressão do resultado seguinte no anterior é menor que 1.[^ross]

## Exemplo
- **Betas:** a regra de Blume ajusta o beta estimado para `2/3·β + 1/3·1`, encolhendo na direção de 1.
- **Fundos:** os quartis de desempenho de um ano se misturam muito no ano seguinte.
- **Backtests:** a melhor de 50 variantes tem desempenho futuro esperado bem abaixo do backtest ([decaimento](../../../trading-quantitativo/regras/pesquisa-e-backtest/espere-decaimento-pos-publicacao.md)).

## Ressalvas
Se há habilidade persistente, a regressão é parcial, não total. A questão é estimar quanto do resultado é sinal: veja [encolhimento](encolha-estimativas-ruidosas.md).

[^ross]: Ross (2009), seção 9.4, exemplo 9.4c.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Aplicação: comparar estratégias, gestores ou regimes](../../trades/comparacao-de-estrategias.md), [Aplicação: hedge e beta por regressão](../../trades/hedge-por-regressao.md)
<!-- /trades:auto -->
