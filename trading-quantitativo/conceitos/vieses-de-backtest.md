---
type: Concept
title: "Vieses de backtest: look-ahead, sobrevivência e outros"
description: "Os erros que fazem um backtest parecer melhor que a realidade: usar dados que ainda não existiam, só ações que sobreviveram, preços que não seriam executados, custos ignorados e ajustes feitos depois de ver o resultado."
tags: [backtest, look-ahead, survivorship, vieses, dados]
x-wiki-asset-class: [quant-acoes, quant-multiativos]
sources:
  - id: metodo
    resource: ../fontes/metodologia-de-backtest-e-execucao.md
    title: "Referências de metodologia de backtest"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Vieses de backtest: look-ahead, sobrevivência e outros

| Viés | Como acontece | Como evitar |
|---|---|---|
| **Look-ahead** | usar informação que não estava disponível na data: balanço publicado 60 dias depois do fim do trimestre, índice com a composição de hoje, dados revisados | use datas de publicação ("point-in-time"), defasagens conservadoras e a composição histórica do universo |
| **Sobrevivência** | testar só nas ações que existem hoje; as que quebraram ou foram deslistadas somem | base com deslistadas e o retorno de deslistagem |
| **Preço de execução** | operar no fechamento que gerou o sinal, ou no mid sem pagar o spread | execute no preço seguinte (abertura, VWAP) e cobre spread e impacto ([custos](custos-de-transacao-e-impacto.md)) |
| **Custos e empréstimo** | ignorar corretagem, impacto, taxa de aluguel para vender a descoberto, ações impossíveis de alugar | modele os custos e restrinja o universo ao negociável |
| **Snooping** | ajustar parâmetros, universo ou período depois de ver o resultado | registre as tentativas e desconte ([overfitting](overfitting-e-multiplos-testes.md)) |
| **Regime** | testar só num período favorável (por exemplo, juros caindo de 1981 a 2020) | teste em subperíodos, outros mercados e ativos |

A conclusão de López de Prado: o backtest serve para **descartar** ideias, não para descobri-las. Rodar backtests até um dar certo é a forma mais comum de overfitting.[^ldp2018]

[^ldp2018]: López de Prado (2018), *Advances in Financial Machine Learning*, cap. 11–12.
