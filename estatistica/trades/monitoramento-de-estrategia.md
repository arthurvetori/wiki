---
type: Trade Type
title: "Aplicação: monitorar uma estratégia em produção"
description: "Usar cartas de controle (EWMA, CUSUM) sobre o P&L, o slippage e o risco para detectar cedo que algo mudou, com uma taxa de falsos alarmes conhecida."
tags: [monitoramento, cusum, ewma, controle, aplicacao]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Aplicação: monitorar uma estratégia em produção

**O que monitorar:**
- **Retorno diário menos o esperado** do backtest (ou o retorno ajustado a risco): CUSUM para detectar queda persistente de desempenho.
- **Slippage médio** por ordem: EWMA.
- **Volatilidade realizada** versus a prevista: carta S ou razão de variâncias.
- **Taxa de acerto**: carta de proporção (fração defeituosa, Ross 13.4).

**Calibração:** escolha os limites pelo **ARL** sob controle (por exemplo, um falso alarme a cada 2 anos de dados diários) e verifique por simulação quanto tempo leva para detectar uma queda realista (por exemplo, Sharpe caindo de 1 para 0).[^ross]

**Limite estatístico importante:** com Sharpe anual de 1, a diferença entre "funciona" e "parou" é de ~0,06 desvio-padrão por dia. Nenhuma carta detecta isso em poucas semanas; espere meses. O monitoramento pega quebras grandes rápido e quebras pequenas devagar ([regra](../regras/monitoramento-e-simulacao/monitore-com-cusum-ou-ewma.md)).

Implementação: `ewma_chart`, `cusum`, `xbar_limits` em [`estatistica.py`](../codigo/estatistica.py).

[^ross]: Ross (2009), cap. 13.

## Regras que usam este trade

<!-- regras:auto -->
* [Monitore estratégias com CUSUM ou EWMA, não com o pior dia](../regras/monitoramento-e-simulacao/monitore-com-cusum-ou-ewma.md) - Quebras de estratégia raramente aparecem como um dia extremo; aparecem como uma sequência de resultados um pouco piores. CUSUM e EWMA acumulam esses desvios pequenos e alarmam muito antes de um limite de perda diária.
* [Teste as sequências de ganhos e perdas](../regras/monitoramento-e-simulacao/teste-sequencias-de-ganhos-e-perdas.md) - Se as perdas vêm agrupadas além do acaso, os trades não são independentes: o risco de drawdown é maior que o calculado e pode haver mudança de regime. O teste de sequências mede isso sem supor distribuição.
<!-- /regras:auto -->
