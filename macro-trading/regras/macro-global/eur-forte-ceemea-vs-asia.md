---
type: Trading Rule
title: "Otimista com EUR: overweight CEEMEA contra Ásia"
description: "Nenhuma moeda EM tem beta negativo ao EUR; CEEMEA tem os maiores betas e a Ásia os menores."
tags: [eur, dxy, ceemea, asia, alocacao-regional]
x-wiki-asset-class: [emfx]
x-wiki-trade-types: [fx-valor-relativo, alocacao-regional]
x-wiki-book-section: "2.5"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 2.5"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Otimista com EUR: overweight CEEMEA contra Ásia

> **Regra:** se espera **EUR mais forte** (DXY mais fraco), fique **overweight em moedas CEEMEA** e **underweight em Ásia**. Se espera EUR mais fraco, faça o contrário. Para ficar vendido, prefira a Ásia à Latam, porque EUR forte costuma vir com commodities fortes, o que ajuda a Latam.

## Por que funciona
- O DXY é o fator macro global mais importante para EMFX. O gráfico do DXY e o do índice EMFX são quase o mesmo.
- De 2003 a 2018, **nenhuma** moeda EM teve beta negativo ao EUR. Os maiores betas são de **ZAR, TRY e BRL**. Até PLN, CZK e HUF sobem **mais** que o EUR contra o USD. Os **menores betas estão na Ásia**, embora o do CNY esteja subindo.
- Canais de transmissão: inflação (FX → juros), dívida em USD (FX → crédito), fluxos de capital e crédito local (USD fraco → crescimento e ações) e commodities (USD forte → commodities mais baratas).

## Evidência
- Uma simulação com previsão perfeita do EUR no mês, alocando 100% do risco da Ásia em CEEMEA quando o EUR sobe e o contrário quando cai, teve pouquíssimos drawdowns. Mesmo uma pequena vantagem em prever o EUR gera bastante alfa.

## Sinal de alerta
- Quando os **betas de EM ao EUR caem muito**, tome cuidado: é sinal de que a relação está estressada.

## Ressalvas
- Prever o EUR é muito difícil. A regra mostra **no que você está apostando** quando tem uma diferença grande de alocação entre CEEMEA e Ásia.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [FX valor relativo (cross EM/EM)](../../trades/fx-valor-relativo.md), [Alocação regional (overweight/underweight)](../../trades/alocacao-regional.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 2.5.
