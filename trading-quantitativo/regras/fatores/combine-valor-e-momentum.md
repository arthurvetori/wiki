---
type: Trading Rule
title: "Combine valor e momentum"
description: "Valor e momentum têm prêmio positivo em quase toda classe de ativo e correlação negativa entre si. A combinação tem Sharpe bem maior e drawdowns menores que cada um isolado."
tags: [valor, momentum, diversificacao, multifator]
x-wiki-asset-class: [quant-acoes, quant-multiativos]
x-wiki-trade-types: [valor, momentum-cross-section, multifator]
sources:
  - id: fatores
    resource: ../../fontes/fatores-e-anomalias.md
    title: "Referências de fatores e anomalias"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Combine valor e momentum

> **Regra:**
> 1. Não opere valor ou momentum sozinhos; combine os dois, com pesos iguais em risco.
> 2. Faça isso em várias classes de ativo (ações, índices, moedas, títulos, commodities).
> 3. Prefira a carteira integrada (um score) se os custos forem relevantes.

## Por que funciona
Momentum compra o que subiu; valor compra o que caiu muito (ficou barato). Os dois tendem a ganhar em momentos diferentes.

## Evidência
Asness, Moskowitz e Pedersen (2013) acham prêmios de valor e de momentum em oito mercados e classes, correlação negativa entre os dois dentro e entre classes, e correlação positiva do mesmo estilo entre classes, sinal de fatores comuns globais.[^amp2013]

## Ressalvas
- A correlação negativa não é garantida em todos os períodos.
- O valor teve uma década ruim (2010s); a combinação amorteceu, mas não evitou, o desempenho fraco.

[^amp2013]: Asness, Moskowitz e Pedersen (2013), *Journal of Finance* 68(3).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Valor (barato menos caro)](../../trades/valor.md), [Momentum cross-section (vencedores menos perdedores)](../../trades/momentum-cross-section.md), [Carteira multifator (valor + momentum + carry + qualidade)](../../trades/multifator.md)
<!-- /trades:auto -->
