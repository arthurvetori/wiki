---
type: Trading Rule
title: "Pondere o vega pela estrutura a termo antes de somar"
description: "Vegas de vencimentos diferentes não se somam: a vol curta mexe mais que a longa. Converta todos para 'pontos do mês de referência' usando a sensibilidade de cada mês."
tags: [vega, estrutura-a-termo, risco, calendario]
x-wiki-asset-class: [opcoes-geral]
x-wiki-trade-types: [calendar]
x-wiki-book-section: "20"
sources:
  - id: natenberg2015
    resource: ../../fontes/natenberg-2015-option-volatility-pricing.md
    title: "Natenberg (2015), cap. 20"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Pondere o vega pela estrutura a termo antes de somar

> **Regra:** para medir o risco de vol implícita de um book com vários vencimentos:
> 1. Escolha um **mês de referência** (em geral, o segundo mês; o primeiro costuma ser instável).
> 2. Estime quanto cada mês se move para cada ponto do mês de referência (por exemplo, 1,0; 0,67; 0,50; 0,37).
> 3. Multiplique o vega de cada mês por essa sensibilidade e **só então** some.

## Evidência (exemplo de Natenberg)
Um book com vegas de +15, −36, −21 e +42 soma **zero**. Ponderado pela estrutura a termo, dá **−4,08** por ponto do mês de referência: a carteira está **vendida** em vol.[^natenberg2015]

## Por que funciona
Por causa da reversão à média, a vol longa reage menos aos choques. Um modelo simples de estrutura a termo tem três entradas: o mês de referência, a vol média e um fator de "chicote" que diz quanto os outros meses acompanham.

## Ressalvas
- As sensibilidades mudam com o regime, e há sazonalidade em commodities.
- O mesmo vale para strikes: o vega de opções muito fora do dinheiro também não se soma 1:1 ao ATM.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Calendar spread (e time butterfly)](../../trades/calendar.md)
<!-- /trades:auto -->

[^natenberg2015]: Natenberg (2015), cap. 20.
