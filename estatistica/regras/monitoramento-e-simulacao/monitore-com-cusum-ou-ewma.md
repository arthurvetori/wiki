---
type: Trading Rule
title: "Monitore estratégias com CUSUM ou EWMA, não com o pior dia"
description: "Quebras de estratégia raramente aparecem como um dia extremo; aparecem como uma sequência de resultados um pouco piores. CUSUM e EWMA acumulam esses desvios pequenos e alarmam muito antes de um limite de perda diária."
tags: [cusum, ewma, monitoramento, quebra-estrutural]
x-wiki-asset-class: [estatistica]
x-wiki-trade-types: [monitoramento-de-estrategia]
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
# Monitore estratégias com CUSUM ou EWMA, não com o pior dia

> **Regra:**
> 1. Monitore o retorno (ou o resíduo contra o esperado) com **CUSUM** ou **EWMA**, além dos limites de perda.
> 2. Calibre os limites pela taxa de falsos alarmes aceitável (ARL sob controle).
> 3. Alarme = investigar e reduzir, não necessariamente desligar.

## Por que funciona
A carta de Shewhart só reage a pontos além de 3 desvios. CUSUM e EWMA somam desvios pequenos e persistentes (Ross, 13.6; Page, 1954).[^ross] Uma estratégia que perdeu o alfa não tem dias piores, tem média menor.

## Evidência
O exemplo 13.6c do livro mostra a EWMA detectando uma subida de 1 desvio na média. O teste `test_cusum_detecta_desvio_pequeno_antes_do_shewhart` em [`test_estatistica.py`](../../codigo/test_estatistica.py) simula um desvio de 1σ e confirma que o CUSUM alarma antes da regra de 3σ.

## Ressalvas
Com Sharpe realista, a mudança diária é minúscula perto do ruído; a detecção leva meses. O monitoramento não substitui entender **por que** a estratégia deveria funcionar.

[^ross]: Ross (2009), cap. 13; Page (1954).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Aplicação: monitorar uma estratégia em produção](../../trades/monitoramento-de-estrategia.md)
<!-- /trades:auto -->
