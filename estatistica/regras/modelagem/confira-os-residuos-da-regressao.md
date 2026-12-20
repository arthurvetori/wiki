---
type: Trading Rule
title: "Confira os resíduos antes de confiar na regressão"
description: "Coeficientes, erros-padrão e previsões só valem se os resíduos se comportam como ruído. Plote os resíduos padronizados; se houver funil, curva ou ondas, corrija com ponderação, transformação ou erros robustos."
tags: [residuos, heterocedasticidade, wls, diagnostico, regressao]
x-wiki-asset-class: [estatistica]
x-wiki-trade-types: [hedge-por-regressao, classificacao-de-sinais]
sources:
  - id: ross2009
    resource: ../../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Confira os resíduos antes de confiar na regressão

> **Regra:**
> 1. Plote os resíduos padronizados contra o ajuste, contra cada x e contra o tempo.
> 2. **Funil** (variância muda com x ou com o tempo): mínimos quadrados ponderados ou erros robustos.
> 3. **Curva:** transforme as variáveis ou acrescente termos.
> 4. **Ondas no tempo:** autocorrelação; corrija os erros-padrão ou modele a dinâmica.
> 5. **Pontos isolados grandes:** verifique se um outlier está determinando o coeficiente.

## Por que funciona
Ross dedica a seção 9.6 à análise de resíduos e as seções 9.7–9.8 às correções (transformação para linearidade e mínimos quadrados ponderados, com pesos inversamente proporcionais à variância).[^ross] Em finanças, volatilidade variável no tempo é a regra, não a exceção.

## Exemplo
Um beta estimado em 3 anos que inclui uma crise: a variância dos resíduos na crise é várias vezes a normal, e esses dias dominam o ajuste. Ponderar pelo inverso da variância (estimada por EWMA) dá um beta mais estável. O teste `test_mqp_da_mais_peso_a_quem_tem_menos_ruido` em [`test_estatistica.py`](../../codigo/test_estatistica.py) ilustra a ponderação.

## Ressalvas
Excluir outliers por conveniência é perigoso: em risco, eles são a informação mais importante. Prefira métodos robustos e reporte os dois resultados.

[^ross]: Ross (2009), seções 9.6–9.8.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Aplicação: hedge e beta por regressão](../../trades/hedge-por-regressao.md), [Aplicação: classificar sinais com regressão logística](../../trades/classificacao-de-sinais.md)
<!-- /trades:auto -->
