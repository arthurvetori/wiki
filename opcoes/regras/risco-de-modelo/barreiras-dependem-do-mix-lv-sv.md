---
type: Trading Rule
title: "Barreiras dependem do mix entre vol local e estocástica"
description: "Modelos que fitam as mesmas vanillas dão preços muito diferentes para one-touches e double-no-touches. Calibre o mix do LSV a exóticos líquidos; os DNTs de ~10% são os mais sensíveis."
tags: [barreiras, lsv, double-no-touch, one-touch, risco-de-modelo]
x-wiki-asset-class: [opcoes-fx]
x-wiki-trade-types: [barreiras-e-touch]
x-wiki-book-section: "8.5"
sources:
  - id: clark2011
    resource: ../../fontes/clark-2011-fx-option-pricing.md
    title: "Clark (2011), seção 8.5"
  - id: wystup2006
    resource: ../../fontes/wystup-2006-fx-options-structured-products.md
    title: "Wystup (2006), seção 3.1"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Barreiras dependem do mix entre vol local e estocástica

> **Regra:** para precificar e hedgear barreiras e touch:
> 1. Não use Black-Scholes puro: os preços de mercado se desviam de forma sistemática.
> 2. Use um modelo que fite as vanillas **e** tenha dinâmica ajustável ([LSV](../../modelos/lsv.md)).
> 3. Calibre o **mix** entre vol local e estocástica a preços de **one-touch e double-no-touch** observados. Os DNTs com valor teórico de ~10% são os mais sensíveis a esse ajuste.
> 4. Como checagem rápida, use o [vanna-volga](../../modelos/vanna-volga.md) com o fator de probabilidade de não tocar.

## Evidência (Clark, seção 8.5)
- No "gráfico do bigode", com preços de uma mesa de FX: one-touches baratos (valor teórico de ~10%) negociam **acima** do teórico (12–13%), há um cruzamento perto de 20%, e os de ~50% negociam **abaixo**. É a marca de caudas gordas.
- Modelos de vol local pura, vol estocástica pura e misturas (25% e 50% de SV) geram "bigodes" diferentes. O mix escolhe qual deles bate com o mercado.[^clark2011]

## Ressalvas
- O mix calibrado muda com o tempo e com o par de moedas.
- Perto da barreira, gamma e vega ficam enormes; o problema de hedge (barrier bending) se soma ao de preço.
- Clark observa que seria melhor analisar cada par separadamente. O gráfico mistura vários pares.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Barreiras, digitais e touch](../../trades/barreiras-e-touch.md)
<!-- /trades:auto -->

[^clark2011]: Clark (2011), seção 8.5.
[^wystup2006]: Wystup (2006), seção 3.1.
