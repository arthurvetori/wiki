---
type: Trading Rule
title: "Escolha explicitamente a dinâmica do smile (sticky strike, delta ou mista)"
description: "Risco, P&L explicado e hedge dependem de como o smile se move com o spot. Defina a hipótese, meça-a nos dados e use um modelo coerente com ela."
tags: [skew, sticky-strike, sticky-delta, lsv, risco-de-modelo]
x-wiki-asset-class: [opcoes-geral, opcoes-fx]
x-wiki-trade-types: [risk-reversal, straddle, barreiras-e-touch]
x-wiki-book-section: "24"
sources:
  - id: natenberg2015
    resource: ../../fontes/natenberg-2015-option-volatility-pricing.md
    title: "Natenberg (2015), cap. 24"
  - id: clark2011
    resource: ../../fontes/clark-2011-fx-option-pricing.md
    title: "Clark (2011), seção 6.8"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Escolha explicitamente a dinâmica do smile (sticky strike, delta ou mista)

> **Regra:**
> 1. Decida se o seu sistema trata o smile como **sticky strike** (vol presa ao strike), **sticky delta/moneyness** (vol presa ao delta) ou uma **mistura**.
> 2. Meça nos dados: depois de um movimento de spot, as vols por strike ficaram paradas ou andaram junto?
> 3. Use um modelo coerente: vol local ≈ sticky strike; vol estocástica ≈ sticky delta; LSV para a mistura.

## Por que funciona
- Natenberg: um skew preso ao strike não é consistente com o que se observa. Na maioria dos mercados, o skew se desloca com o preço e com o nível da vol. Ele sugere usar moneyness em log, ou desvios-padrão, como eixo (cap. 24).[^natenberg2015]
- Clark: a escolha muda o preço de exóticos e é a razão de ser do LSV (seção 6.8).[^clark2011]

## Ressalvas
- A dinâmica muda com o regime: em pânico, a vol sobe em todos os strikes.
- A mesma escolha afeta o delta (veja [Com skew, delta neutro não é neutro](delta-real-com-skew.md)).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Risk reversal](../../trades/risk-reversal.md), [Straddle](../../trades/straddle.md), [Barreiras, digitais e touch](../../trades/barreiras-e-touch.md)
<!-- /trades:auto -->

[^natenberg2015]: Natenberg (2015), cap. 24.
[^clark2011]: Clark (2011), seção 6.8.
