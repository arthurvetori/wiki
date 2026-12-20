---
type: Trading Rule
title: "Teste as sequências de ganhos e perdas"
description: "Se as perdas vêm agrupadas além do acaso, os trades não são independentes: o risco de drawdown é maior que o calculado e pode haver mudança de regime. O teste de sequências mede isso sem supor distribuição."
tags: [runs-test, sequencias, dependencia, drawdown]
x-wiki-asset-class: [estatistica]
x-wiki-trade-types: [teste-de-aleatoriedade, monitoramento-de-estrategia]
sources:
  - id: ross2009
    resource: ../../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Teste as sequências de ganhos e perdas

> **Regra:**
> 1. Codifique os trades (ou dias) como ganho/perda e aplique o **teste de sequências**.
> 2. **Poucas sequências** (perdas agrupadas): dependência ou regimes. Simule drawdowns com blocos e considere filtros de regime.
> 3. **Muitas sequências** (alternância): possível reversão no curto prazo dos resultados.

## Por que funciona
O número de sequências de uma série aleatória com n uns e m zeros tem distribuição exata conhecida (Ross, eq. 12.5.1); no exemplo 12.5a, 20 sequências em 30 jogos dão p-valor de 0,018.[^ross] Se os trades são independentes, o risco de drawdown se calcula pela binomial; se não são, essa conta é otimista.

## Exemplo
Uma estratégia com 55% de acerto e trades independentes tem probabilidade pequena de 8 perdas seguidas em 200 trades; se as perdas se agrupam, essas sequências aparecem muito mais. O teste `test_runs_ex_12_5a` em [`test_estatistica.py`](../../codigo/test_estatistica.py) reproduz o exemplo do livro.

## Ressalvas
O teste só olha o sinal (ganho/perda), não o tamanho. Com amostras pequenas o poder é baixo.

[^ross]: Ross (2009), seção 12.5.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Aplicação: testar se há padrão (ou se é ruído)](../../trades/teste-de-aleatoriedade.md), [Aplicação: monitorar uma estratégia em produção](../../trades/monitoramento-de-estrategia.md)
<!-- /trades:auto -->
