---
type: Trading Rule
title: "Dimensione pela volatilidade prevista, com teto de alavancagem"
description: "A volatilidade é previsível e o retorno não. Escalar cada posição e a carteira pelo inverso da volatilidade recente mantém o risco estável e, em vários fatores, aumenta o Sharpe."
tags: [vol-targeting, dimensionamento, risco, alavancagem]
x-wiki-asset-class: [quant-acoes, quant-multiativos]
x-wiki-trade-types: [vol-targeting, trend-following, momentum-cross-section, risk-parity]
sources:
  - id: fatores
    resource: ../../fontes/fatores-e-anomalias.md
    title: "Referências de fatores e anomalias"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Dimensione pela volatilidade prevista, com teto de alavancagem

> **Regra:**
> 1. Tamanho = risco-alvo / volatilidade prevista (1–3 meses de dados diários ou EWMA).
> 2. Aplique a escala por ativo (para pesos de risco iguais) e na carteira (para um risco total estável).
> 3. Imponha **teto de alavancagem** e suavize as mudanças para não girar demais.

## Por que funciona
Sem escala, ativos e períodos voláteis dominam o resultado. Como a volatilidade é persistente, a previsão é boa; como o retorno esperado não sobe na mesma proporção, cortar posição em alta volatilidade melhora a relação risco-retorno.

## Evidência
- Moskowitz, Ooi e Pedersen (2012) escalam cada futuro para 40% de volatilidade ex-ante.[^mop2012]
- Moreira e Muir (2017): fatores escalados pela variância recente têm alfa e Sharpe maiores.[^mm2017]

## Ressalvas
Estudos posteriores acham ganhos menores fora da amostra e em alguns fatores. Em quedas instantâneas a volatilidade estimada sobe depois do prejuízo. Veja [dimensionamento](../../conceitos/dimensionamento-de-posicao.md).

[^mop2012]: Moskowitz, Ooi e Pedersen (2012), *Journal of Financial Economics* 104(2).
[^mm2017]: Moreira e Muir (2017), *Journal of Finance* 72(4).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Vol targeting (gestão pela volatilidade)](../../trades/vol-targeting.md), [Trend following (time-series momentum)](../../trades/trend-following.md), [Momentum cross-section (vencedores menos perdedores)](../../trades/momentum-cross-section.md), [Risk parity (paridade de risco)](../../trades/risk-parity.md)
<!-- /trades:auto -->
