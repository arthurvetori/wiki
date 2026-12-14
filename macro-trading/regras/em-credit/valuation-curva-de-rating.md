---
type: Trading Rule
title: "Valuation em crédito: curva de rating contra spread"
description: "Ajuste uma curva exponencial do spread contra o rating (outlooks como meio degrau): comprar os 5 mais baratos e vender os 5 mais caros gerou alfa; o spread EM HY contra US HY é amplo demais para operar."
tags: [valuation, rating, spread, curva-exponencial, long-short]
x-wiki-asset-class: [em-credit]
x-wiki-trade-types: [credito-valor-relativo]
x-wiki-book-section: "9.11"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 9.11"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Valuation em crédito EM

> **Regra:** estime uma **curva exponencial** do spread (bucket de 7 a 10 anos) contra o **rating médio** (outlooks positivos e negativos contam como meio degrau). **Compre os 5 países mais baratos** (spread acima da curva) e **venda os 5 mais caros**, com caixa neutro.

## Evidência e ressalvas
- A estratégia (Citi) mostrou um bom Sharpe, mas isso reflete em parte **como os defaults ficaram raros**. Os autores querem ver o resultado fora da amostra numa fase ruim do ciclo de crédito antes de confiar totalmente.
- Por classe de ativo, o **spread EM HY contra US HY** tem uma faixa larga demais (de −1.000 a +1.000 bp) e é difícil de ajustar por rating, duration e composição setorial (por exemplo, o peso do petróleo no US HY em 2015). Não serve para operar.
- O spread EM HY contra US HY é explicado sobretudo pelo **diferencial de crescimento**.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Valor relativo em crédito](../../trades/credito-valor-relativo.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 9.11.
