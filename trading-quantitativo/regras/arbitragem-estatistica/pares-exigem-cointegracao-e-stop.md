---
type: Trading Rule
title: "Pares exigem cointegração testada, stop e saída por tempo"
description: "Correlação alta não faz um par. Exija spread estacionário com meia-vida curta, e saia quando o spread passar de um limite ou não reverter em poucas meias-vidas: é assim que se perde em pares."
tags: [pares, cointegracao, stop-loss, meia-vida]
x-wiki-asset-class: [quant-acoes]
x-wiki-trade-types: [pares, stat-arb-residual]
sources:
  - id: arbest
    resource: ../../fontes/arbitragem-estatistica-e-microestrutura.md
    title: "Referências de arbitragem estatística e microestrutura"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Pares exigem cointegração testada, stop e saída por tempo

> **Regra:**
> 1. Selecione pares com **spread estacionário** (teste de cointegração) e meia-vida menor que o horizonte de operação.
> 2. Entre a ~2 desvios-padrão; saia no retorno à média, num **stop** (por exemplo, 4 desvios) ou depois de 2–3 **meias-vidas** sem reverter.
> 3. Reestime a relação periodicamente e prefira pares com razão econômica (mesmo negócio).

## Por que funciona
A perda típica de pares não vem do ruído: vem da relação que **quebra** (fusão, mudança de negócio). Stops e saídas por tempo cortam essas posições antes que dominem o resultado.

## Evidência
- Gatev, Goetzmann e Rouwenhorst (2006): até ~11% ao ano de excesso com a regra de distância (1962–2002).[^ggr]
- Do e Faff (2010): o retorno caiu para ~0,24% ao mês em 2003–2009; até 70% da queda se explica por mais risco de arbitragem, isto é, pares que divergem e não voltam.[^df2010]

## Ressalvas
Stops em estratégias de reversão vendem justamente quando o sinal é mais forte. Calibre o limite fora da amostra e aceite que algumas saídas serão no pior momento.

Implementação: `pairs_backtest` (com `stop`) e `ou_half_life` em [`quant.py`](../../codigo/quant.py).

[^ggr]: Gatev, Goetzmann e Rouwenhorst (2006), *Review of Financial Studies* 19(3).
[^df2010]: Do e Faff (2010), *Financial Analysts Journal* 66(4).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Pairs trading](../../trades/pares.md), [Arbitragem estatística por resíduos (PCA ou ETFs)](../../trades/stat-arb-residual.md)
<!-- /trades:auto -->
