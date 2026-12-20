---
type: Concept
title: "Lei fundamental da gestão ativa: IR = IC·√amplitude"
description: "A relação de Grinold entre a qualidade das previsões (IC), o número de apostas independentes (amplitude) e o information ratio. Explica por que quants preferem muitas apostas pequenas."
tags: [grinold, information-ratio, ic, breadth, gestao-ativa]
x-wiki-asset-class: [quant-acoes, quant-multiativos]
sources:
  - id: metodo
    resource: ../fontes/metodologia-de-backtest-e-execucao.md
    title: "Referências de metodologia de backtest"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Lei fundamental da gestão ativa: IR = IC·√amplitude

## A fórmula
`IR ≈ IC · √BR`[^grinold]
- **IC (information coefficient):** correlação entre a previsão e o retorno realizado. Um IC de 0,05 já é bom em ações.
- **BR (breadth):** número de apostas **independentes** por ano.
- **IR:** retorno ativo / risco ativo (o Sharpe do alfa).

Exemplo: IC = 0,05 com 400 apostas independentes por ano dá IR ≈ 1,0. Um gestor discricionário com IC = 0,10 e 20 apostas tem IR ≈ 0,45.

## Consequências
- Quants ganham pela **amplitude**: muitos ativos, muitos rebalanceamentos, sinais fracos.
- As apostas precisam ser **independentes**. 500 ações do mesmo setor com o mesmo fator não são 500 apostas. É por isso que se neutraliza mercado e setor.
- A versão completa (Clarke, de Silva e Thorley, 2002) acrescenta o **coeficiente de transferência**: restrições (sem venda a descoberto, limites de peso) reduzem o IR efetivo.

Implementação: `information_ratio_fundamental_law` em [`quant.py`](../codigo/quant.py).

[^grinold]: Grinold (1989), *Journal of Portfolio Management* 15(3); Grinold e Kahn (2000), cap. 6.
