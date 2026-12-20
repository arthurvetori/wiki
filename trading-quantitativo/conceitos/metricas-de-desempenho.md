---
type: Concept
title: "Métricas de desempenho: Sharpe, drawdown e companhia"
description: "Como medir uma estratégia: Sharpe e seu erro-padrão, Sortino, drawdown máximo, Calmar, taxa de acerto e payoff, giro. E por que o Sharpe sozinho engana."
tags: [sharpe, drawdown, sortino, calmar, metricas]
x-wiki-asset-class: [quant-acoes, quant-multiativos]
sources:
  - id: metodo
    resource: ../fontes/metodologia-de-backtest-e-execucao.md
    title: "Referências de metodologia de backtest"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Métricas de desempenho: Sharpe, drawdown e companhia

| Métrica | Definição | Cuidado |
|---|---|---|
| **Sharpe** | média do excesso de retorno / desvio-padrão, anualizado por √(períodos por ano) | supõe retornos independentes; com autocorrelação, anualizar por √12 ou √252 erra (Lo, 2002)[^lo2002] |
| **Sortino** | média / desvio só dos retornos negativos | útil quando a distribuição é assimétrica |
| **Drawdown máximo** | maior queda do pico ao vale da curva de capital | cresce com o tamanho da amostra: compare em janelas iguais |
| **Calmar** | retorno anual / drawdown máximo | instável, depende de um único evento |
| **Taxa de acerto e payoff** | % de trades ganhadores e ganho médio / perda média | estratégias de tendência ganham pouco e muito; vendas de volatilidade ganham muito e pouco |
| **Giro** | fração da carteira negociada por período | decide se a estratégia sobrevive aos custos ([regra](../regras/execucao-e-risco/custos-decidem-a-estrategia.md)) |

## O erro-padrão do Sharpe
Com retornos IID, o erro-padrão do Sharpe estimado em T períodos é cerca de `√((1 + SR²/2)/T)` (no Sharpe por período). Na prática: um Sharpe anual de 0,5 medido em 5 anos tem erro-padrão de uns 0,45, ou seja, não dá para distinguir de zero. Com assimetria negativa e caudas grossas, o erro é maior. O **Sharpe probabilístico** (PSR) incorpora isso, e o **deflacionado** (DSR) ainda desconta quantas estratégias foram testadas: veja [overfitting](overfitting-e-multiplos-testes.md).[^bl2014]

## Por que o Sharpe engana
- **Assimetria negativa:** vender opções fora do dinheiro produz um Sharpe alto até o dia do crash ([venda de volatilidade](../trades/venda-de-volatilidade.md)).
- **Preços suavizados:** ativos ilíquidos avaliados por modelo têm volatilidade aparente baixa.
- **Seleção:** o melhor de 100 backtests tem Sharpe alto por construção.

Implementação: `sharpe`, `max_drawdown`, `probabilistic_sharpe` em [`quant.py`](../codigo/quant.py).

[^lo2002]: Lo (2002), *Financial Analysts Journal* 58(4).
[^bl2014]: Bailey e López de Prado (2014), *Journal of Portfolio Management* 40(5).
