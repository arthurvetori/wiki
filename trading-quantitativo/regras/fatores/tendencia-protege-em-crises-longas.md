---
type: Trading Rule
title: "Use trend following como proteção em crises longas, não em quedas instantâneas"
description: "Trend following historicamente ganhou nas grandes crises que duram meses, porque tem tempo de virar vendido. Em quedas de um dia (gap) não protege. Use como diversificador, não como seguro."
tags: [trend-following, crise, diversificacao, convexidade]
x-wiki-asset-class: [quant-multiativos]
x-wiki-trade-types: [trend-following, venda-de-volatilidade, risk-parity]
sources:
  - id: fatores
    resource: ../../fontes/fatores-e-anomalias.md
    title: "Referências de fatores e anomalias"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Use trend following como proteção em crises longas, não em quedas instantâneas

> **Regra:**
> 1. Use trend following como **diversificador** de carteiras de ações e de estratégias com cauda negativa (carry, venda de volatilidade).
> 2. Não conte com ele para quedas instantâneas: é preciso tempo para o sinal virar.
> 3. Combine horizontes (1, 3 e 12 meses) para reagir mais cedo sem girar demais.

## Por que funciona
Crises longas são sequências de quedas; o sinal de tendência vira vendido no começo e ganha no resto. O perfil de retorno se parece com o de um straddle comprado.

## Evidência
- Moskowitz, Ooi e Pedersen (2012): a estratégia diversificada vai melhor nos mercados extremos.[^mop2012]
- Hurst, Ooi e Pedersen (2017): ganhou em 8 das 10 piores crises de uma carteira 60/40 desde 1880 (pesquisa de uma gestora que vende a estratégia).[^hop2017]

## Ressalvas
Em mercados laterais e com reversões bruscas (2011–2013, por exemplo), perde por muitos meses. Em fevereiro de 2018 e março de 2020 a queda foi rápida demais para a maioria dos sinais lentos.

[^mop2012]: Moskowitz, Ooi e Pedersen (2012), *Journal of Financial Economics* 104(2).
[^hop2017]: Hurst, Ooi e Pedersen (2017), *Journal of Portfolio Management* 44(1).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Trend following (time-series momentum)](../../trades/trend-following.md), [Venda sistemática de volatilidade](../../trades/venda-de-volatilidade.md), [Risk parity (paridade de risco)](../../trades/risk-parity.md)
<!-- /trades:auto -->
