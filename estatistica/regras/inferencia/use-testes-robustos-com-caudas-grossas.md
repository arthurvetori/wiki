---
type: Trading Rule
title: "Com caudas grossas, confirme com testes não paramétricos ou bootstrap"
description: "Um ou dois dias extremos podem dominar a média e o desvio. Confirme o resultado do teste t com o teste do sinal, o de postos ou o bootstrap, que não dependem da normalidade."
tags: [nao-parametrico, caudas-grossas, robustez, teste-do-sinal]
x-wiki-asset-class: [estatistica]
x-wiki-trade-types: [teste-de-estrategia, comparacao-de-estrategias]
sources:
  - id: ross2009
    resource: ../../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Com caudas grossas, confirme com testes não paramétricos ou bootstrap

> **Regra:**
> 1. Rode o teste t **e** um teste não paramétrico (sinal ou postos com sinal) ou um bootstrap.
> 2. Se os resultados divergem, investigue os outliers: o resultado depende de poucos dias?
> 3. Reporte o resultado sem os 1% de dias extremos como análise de sensibilidade.

## Por que funciona
O teste do sinal usa só se cada retorno é positivo ou negativo (binomial); o de postos usa a ordem. Nenhum é afetado pelo tamanho de um outlier (Ross, cap. 12).[^ross] O bootstrap usa a distribuição empírica em vez da normal (cap. 15).

## Exemplo
Uma estratégia de venda de opções ganha pouco em 95% dos dias e perde muito em 5%. O teste t pode dar significativo num período sem crises; o teste do sinal mostra que a mediana é positiva, mas o que importa é a cauda. O inverso acontece em trend following: a mediana pode ser negativa e a média positiva, puxada por poucos ganhos grandes. Os testes contam histórias diferentes, e as duas importam.

## Ressalvas
O teste do sinal testa a **mediana**, não a média; para quem se importa com o P&L total, a média é o que conta. Os não paramétricos servem para checar robustez, não para substituir a análise da cauda.

[^ross]: Ross (2009), cap. 12 e 15.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Aplicação: testar se uma estratégia ganha dinheiro](../../trades/teste-de-estrategia.md), [Aplicação: comparar estratégias, gestores ou regimes](../../trades/comparacao-de-estrategias.md)
<!-- /trades:auto -->
