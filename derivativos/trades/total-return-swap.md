---
type: Trade Type
title: "Total return swap (TRS)"
description: "Troca o retorno total de uma carteira de ativos de crédito por uma taxa flutuante mais spread. Funciona como financiamento: o banco compra os ativos e o cliente fica com o risco econômico."
tags: [total-return-swap, financiamento, credito, alavancagem]
x-wiki-asset-class: [credito]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Total return swap (TRS)

**Mecânica (cap. 25):** quem paga o retorno total entrega cupons e valorização (e recebe as desvalorizações). Em troca, recebe a taxa flutuante + spread.[^hull2022]

**Uso típico (financiamento):** o cliente quer comprar uma carteira; o banco a compra e entra num TRS em que paga ao cliente o retorno dos ativos e recebe flutuante + spread. O banco fica exposto ao risco de default **conjunto** (do cliente **e** dos ativos), menor que num empréstimo simples.

**Em macro-trading:** veja [derivativos como armas de alfa](../../macro-trading/regras/portfolio/derivativos-alfa.md), que inclui TRS.

## Regras que usam este trade

<!-- regras:auto -->
* [Use probabilidades neutras ao risco no preço (CVA) e reais nos cenários (PFE, credit VaR)](../regras/xva/probabilidade-neutra-ao-risco-no-preco-real-no-cenario.md) - As probabilidades de default implícitas nos spreads são bem maiores que as históricas. Para apreçar CVA e CDS, use as neutras ao risco; para limites, PFE e credit VaR, as reais.
<!-- /regras:auto -->

[^hull2022]: Hull (2022).
