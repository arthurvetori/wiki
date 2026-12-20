---
type: Trading Rule
title: "Confira a convenção de delta e de ATM antes de ler ou cotar uma opção de FX"
description: "Pips ou premium-adjusted, spot ou forward, ATMF ou ATM DNS: cada par tem uma convenção. Usar a errada desloca o strike do 25Δ e o ATM, e a vol lida fica errada."
tags: [fx, convencoes, delta, premium-adjusted, atm]
x-wiki-asset-class: [opcoes-fx]
x-wiki-trade-types: [risk-reversal, strangle, straddle]
x-wiki-book-section: "3"
sources:
  - id: clark2011
    resource: ../../fontes/clark-2011-fx-option-pricing.md
    title: "Clark (2011), seção 3"
  - id: wystup2006
    resource: ../../fontes/wystup-2006-fx-options-structured-products.md
    title: "Wystup (2006), seções 1.2.6-1.2.8"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Confira a convenção de delta e de ATM antes de ler ou cotar uma opção de FX

> **Regra:** antes de transformar cotações (ATM, RR, BF) em strikes e preços:
> 1. **Moeda do prêmio:** CCY2 → delta em **pips**; CCY1 → **premium-adjusted** (por exemplo, USD/BRL, USD/JPY e USD/MXN usam premium-adjusted).
> 2. **Spot ou forward:** desde 2008, o mercado usa sobretudo **delta forward**. Confira a prática atual para o par e o prazo.
> 3. **ATM:** DNS (straddle delta-neutral) na maioria dos pares; **ATMF** em pares com moedas latino-americanas (BRL, MXN).
> 4. **Butterfly cotado = strangle de mercado**, que não é a mesma coisa que o butterfly do smile. Em smiles muito assimétricos, a diferença importa.

## Por que funciona
Cada convenção dá um strike diferente para o "mesmo" 25Δ. Com vols altas e prazos longos (comuns em emergentes), a diferença chega a vários por cento do spot.[^clark2011]

## Implementação
[`fx_strike_from_delta`](../../codigo/opcoes.py) e [`fx_atm_dns_strike`](../../codigo/opcoes.py) implementam as quatro convenções. Os testes fazem a ida e volta. Veja [convenções de FX](../../conceitos/convencoes-fx.md).

## Ressalvas
- As convenções mudam: Clark lembra que 2008 alterou a prática. Confira com a mesa ou o provedor (Bloomberg, por exemplo).
- Wystup (2006) foi escrito antes dessa mudança.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Risk reversal](../../trades/risk-reversal.md), [Strangle](../../trades/strangle.md), [Straddle](../../trades/straddle.md)
<!-- /trades:auto -->

[^clark2011]: Clark (2011), seção 3.
[^wystup2006]: Wystup (2006), seções 1.2.6-1.2.8.
