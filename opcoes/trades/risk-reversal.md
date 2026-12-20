---
type: Trade Type
title: "Risk reversal"
description: "Compra uma call OTM e vende uma put OTM (ou o contrário), em geral 25Δ. Com hedge de delta, é uma aposta pura no skew; sem hedge, é uma visão direcional financiada."
tags: [risk-reversal, skew, fx, vanna]
x-wiki-asset-class: [opcoes-geral, opcoes-fx]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
  - id: wystup2006
    resource: ../fontes/wystup-2006-fx-options-structured-products.md
  - id: clark2011
    resource: ../fontes/clark-2011-fx-option-pricing.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Risk reversal

**Montagem:** +call 25Δ, −put 25Δ (ou o inverso). Em FX, o **RR** também é a cotação do skew: `σ(call 25Δ) − σ(put 25Δ)`.

**Dois usos:**
1. **Direcional financiado:** a put vendida paga a call comprada (por exemplo, um exportador ou importador).
2. **Aposta no skew (Natenberg, cap. 24):** com hedge de delta e as pernas escolhidas para ter o **mesmo vega**, o trade fica sensível sobretudo à **inclinação** do smile, não ao nível da vol.

**Gregas:** perto de zero em vega se balanceado. A exposição principal é a **vanna**, base do [vanna-volga](../modelos/vanna-volga.md).

**Risk reversal flip (Wystup 1.4.3):** uma variação que inverte a posição se o spot cruzar um nível.

Veja [Opere skew e curtose isolados](../regras/skew/opere-skew-e-curtose-isolados.md).

## Regras que usam este trade

<!-- regras:auto -->
* [Com skew, delta neutro não é neutro](../regras/skew/delta-real-com-skew.md) - Se a vol sobe quando o preço cai (ações), um straddle 'delta-neutro' na verdade está vendido em delta; em commodities com skew de demanda, comprado. Ajuste o delta pela dinâmica do skew.
* [Confira a convenção de delta e de ATM antes de ler ou cotar uma opção de FX](../regras/fx/confira-convencao-antes-de-cotar.md) - Pips ou premium-adjusted, spot ou forward, ATMF ou ATM DNS: cada par tem uma convenção. Usar a errada desloca o strike do 25Δ e o ATM, e a vol lida fica errada.
* [Escolha explicitamente a dinâmica do smile (sticky strike, delta ou mista)](../regras/skew/escolha-a-dinamica-do-smile.md) - Risco, P&L explicado e hedge dependem de como o smile se move com o spot. Defina a hipótese, meça-a nos dados e use um modelo coerente com ela.
* [Opere skew com risk reversal vega-neutro e curtose com dragonfly](../regras/skew/opere-skew-e-curtose-isolados.md) - Para apostar só na inclinação do smile, use risk reversals com pernas de mesmo vega e hedge de delta. Para apostar só nas asas, compre ou venda strangles contra straddles na proporção vega-neutra.
* [Use o vanna-volga como regra de bolso, não como modelo](../regras/risco-de-modelo/vanna-volga-com-cuidado.md) - O vanna-volga ajusta o preço Black-Scholes pelo custo de hedgear vanna e volga com RR e BF. É rápido e intuitivo, mas assume que o RR não tem volga e o BF não tem vanna, e precisa de ajustes por produto.
<!-- /regras:auto -->
