---
type: Trading Rule
title: "Corrija o erro-padrão para autocorrelação e volatilidade variável"
description: "As fórmulas de livro supõem observações independentes. Retornos de estratégias, sobretudo com posições que se sobrepõem, têm autocorrelação e volatilidade em grupos. Use Newey-West ou bootstrap em blocos."
tags: [newey-west, autocorrelacao, erro-padrao, sobreposicao]
x-wiki-asset-class: [estatistica]
x-wiki-trade-types: [teste-de-estrategia, comparacao-de-estrategias, teste-de-aleatoriedade]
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
# Corrija o erro-padrão para autocorrelação e volatilidade variável

> **Regra:**
> 1. Antes de testar, olhe a autocorrelação dos retornos (e dos quadrados).
> 2. Use o erro-padrão de **Newey-West** para médias e coeficientes de regressão quando houver dependência.
> 3. Com **retornos sobrepostos** (por exemplo, retorno de 12 meses calculado todo mês), a correção é obrigatória: as observações compartilham 11 meses.

## Por que funciona
Com autocorrelação positiva, `Var(X̄) = (σ²/n)·(1 + 2Σρₖ(1 − k/n))`, maior que σ²/n. As fórmulas de Ross (que supõem independência, cap. 6–8) subestimam o erro e exageram o t. Newey e West (1987) estimam a variância de longo prazo de forma consistente.[^nw]

## Exemplo
Um AR(1) com coeficiente 0,5 tem variância de longo prazo cerca de 3 vezes a ingênua: o erro-padrão correto é ~1,7 vez maior e o t cai na mesma proporção. O teste `test_newey_west_maior_com_autocorrelacao` em [`test_estatistica.py`](../../codigo/test_estatistica.py) verifica isso.

## Ressalvas
O número de defasagens importa: poucas não corrigem, muitas deixam o estimador ruidoso. Para estatísticas sem fórmula (Sharpe, drawdown), use [bootstrap em blocos](../monitoramento-e-simulacao/bootstrap-preserve-a-dependencia.md).

[^nw]: Newey e West (1987), *Econometrica* 55(3).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Aplicação: testar se uma estratégia ganha dinheiro](../../trades/teste-de-estrategia.md), [Aplicação: comparar estratégias, gestores ou regimes](../../trades/comparacao-de-estrategias.md), [Aplicação: testar se há padrão (ou se é ruído)](../../trades/teste-de-aleatoriedade.md)
<!-- /trades:auto -->
