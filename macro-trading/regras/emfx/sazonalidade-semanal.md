---
type: Trading Rule
title: "Sazonalidade semanal gera alfa"
description: "Sazonais semanais (janela de 10 anos, gatilho de 1% acima da mediana, ajuste por vol) tiveram IR 1,0 agregado; ZAR é o melhor caso."
tags: [sazonalidade, zar, calendario]
x-wiki-asset-class: [emfx]
x-wiki-trade-types: [sazonal-fx]
x-wiki-book-section: "4.11"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 4.11"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Sazonalidade semanal

> **Regra:** posicione-se nas **sazonalidades semanais** com excesso de retorno acima de **1%** em relação à mediana, ajuste por volatilidade e combine as moedas.

## Método
- Janela de **10 anos**. Uma "semana" é qualquer bloco de 5 dias úteis, independentemente do dia em que começa, para alinhar as mesmas datas do calendário.
- Sazonal = mediana do retorno daquela semana menos a média de todas as medianas semanais.

## Evidência
- **IR 1,0** no agregado. 15 de 21 moedas tiveram IR positivo.
- Melhores casos: **ZAR (IR 0,95)**, depois ILS, CLP, SGD, KRW e THB. Pior: TRY (−0,4).
- Causas possíveis: dividendos de grandes empresas, necessidades de liquidez no fim do ano, etc.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Sazonalidade em FX](../../trades/sazonal-fx.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 4.11.
