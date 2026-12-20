---
type: Trading Rule
title: "Com skew, delta neutro não é neutro"
description: "Se a vol sobe quando o preço cai (ações), um straddle 'delta-neutro' na verdade está vendido em delta; em commodities com skew de demanda, comprado. Ajuste o delta pela dinâmica do skew."
tags: [skew, delta, sticky-strike, sticky-delta, vanna]
x-wiki-asset-class: [opcoes-geral, opcoes-fx]
x-wiki-trade-types: [straddle, risk-reversal]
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

# Com skew, delta neutro não é neutro

> **Regra:** antes de dizer que a carteira é delta-neutra, pergunte como a vol implícita se move com o preço:
> - **Skew de investimento (ações, índices):** a vol sobe quando o preço cai. Um long straddle "neutro" prefere a queda, ou seja, está **vendido em delta** na prática.
> - **Skew de demanda (agrícolas, energia):** a vol sobe com o preço. O long straddle está **comprado em delta**.
> - Use um **delta ajustado pelo smile** (sticky delta, moneyness ou o delta do modelo LSV) para hedgear.

## Por que funciona
O delta de Black-Scholes assume vol fixa (sticky strike). Se o smile anda com o spot, o preço da opção muda também pela vol, e o delta efetivo é `Δ_BS + vega × ∂σ/∂S`.

## Evidência
- Natenberg descreve o efeito para índices de ações e commodities (cap. 24).[^natenberg2015]
- Clark: a vol estocástica pura é sticky delta e a vol local é sticky strike. O mercado de FX fica entre os dois, por isso se usa o LSV (seção 6.8).[^clark2011]

## Ressalvas
- A velocidade com que a vol muda com o preço é instável e difícil de estimar.
- Em FX, o sinal do efeito depende do par (por exemplo, em USD/EM a vol sobe com o USD).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Straddle](../../trades/straddle.md), [Risk reversal](../../trades/risk-reversal.md)
<!-- /trades:auto -->

[^natenberg2015]: Natenberg (2015), cap. 24.
[^clark2011]: Clark (2011), seção 6.8.
