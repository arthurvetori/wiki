---
type: Trading Rule
title: "Carry ganha devagar e perde em crises de liquidez: diversifique e limite"
description: "Carry tem prêmio em todas as classes, mas as quedas coincidem com recessões globais e crises de liquidez, quando tudo perde junto. Diversifique entre classes e combine com tendência."
tags: [carry, risco-de-cauda, liquidez, diversificacao]
x-wiki-asset-class: [quant-multiativos]
x-wiki-trade-types: [carry-multiativos, trend-following]
sources:
  - id: fatores
    resource: ../../fontes/fatores-e-anomalias.md
    title: "Referências de fatores e anomalias"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Carry ganha devagar e perde em crises de liquidez: diversifique e limite

> **Regra:**
> 1. Monte o carry em **várias classes** ao mesmo tempo, não só em moedas.
> 2. Combine com [trend following](../../trades/trend-following.md), que tende a sair das posições que começam a perder.
> 3. Dimensione pela perda em crises passadas (2008), não pela volatilidade em tempos calmos.

## Por que funciona
Diversificar entre classes reduz o risco idiossincrático; o risco comum (liquidez global) permanece e é a fonte do prêmio.

## Evidência
- Koijen, Moskowitz, Pedersen e Vrugt (2018): carry prevê retornos em todas as classes, e as "carry downturns" coincidem com recessões globais e crises de liquidez.[^kmpv]
- Brunnermeier, Nagel e Pedersen (2008): o carry de moedas tem assimetria negativa, com quedas bruscas quando a liquidez some.[^bnp]

## Ressalvas
Em crises, as correlações entre classes sobem e a diversificação diminui justamente quando é mais necessária.

[^kmpv]: Koijen, Moskowitz, Pedersen e Vrugt (2018), *Journal of Financial Economics* 127(2).
[^bnp]: Brunnermeier, Nagel e Pedersen (2008), *NBER Macroeconomics Annual* 23.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Carry multiativos](../../trades/carry-multiativos.md), [Trend following (time-series momentum)](../../trades/trend-following.md)
<!-- /trades:auto -->
