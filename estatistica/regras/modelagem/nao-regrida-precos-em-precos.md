---
type: Trading Rule
title: "Não regrida preços em preços: use retornos ou teste cointegração"
description: "Duas séries com tendência têm correlação e R² altos mesmo sem relação nenhuma (regressão espúria). Regrida retornos em retornos; regredir níveis só faz sentido com cointegração testada."
tags: [regressao-espuria, cointegracao, nao-estacionariedade, correlacao]
x-wiki-asset-class: [estatistica]
x-wiki-trade-types: [hedge-por-regressao, teste-de-aleatoriedade]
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
# Não regrida preços em preços: use retornos ou teste cointegração

> **Regra:**
> 1. Regrida **variações** (retornos, mudanças de taxa), não níveis.
> 2. Se a hipótese é de equilíbrio entre níveis (pares, curva), teste **cointegração** antes de confiar no coeficiente.
> 3. Desconfie de R² alto com Durbin-Watson baixo (resíduos fortemente autocorrelacionados).

## Por que funciona
As fórmulas de inferência da regressão (Ross, cap. 9) supõem erros independentes com variância constante. Com séries não estacionárias, os resíduos herdam a tendência, e o t e o R² não seguem as distribuições usuais. Granger e Newbold (1974) mostraram que regressões entre passeios aleatórios independentes rejeitam "β = 0" na maioria das vezes.[^gn]

## Exemplo
Dois passeios aleatórios independentes de 500 dias costumam ter |correlação| de níveis acima de 0,5. A correlação dos retornos dos mesmos dados fica perto de zero.

## Ressalvas
Regressões em níveis são legítimas quando as séries são cointegradas: veja [cointegração e OU](../../../trading-quantitativo/conceitos/cointegracao-e-ornstein-uhlenbeck.md). Ross apresenta a correlação como medida de **associação linear** (seção 2.6): ela não diz nada sobre causa, nem sobre relação estável no tempo.[^ross]

[^gn]: Granger e Newbold (1974), *Journal of Econometrics* 2(2).
[^ross]: Ross (2009), seção 2.6 e cap. 9.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Aplicação: hedge e beta por regressão](../../trades/hedge-por-regressao.md), [Aplicação: testar se há padrão (ou se é ruído)](../../trades/teste-de-aleatoriedade.md)
<!-- /trades:auto -->
