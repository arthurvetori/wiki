---
type: Concept
title: "Convenções de opções de câmbio (deltas, ATM, cotação)"
description: "Em FX, as opções são cotadas em vol e por delta. Há quatro deltas (spot ou forward, pips ou premium-adjusted) e duas definições de ATM. Errar a convenção desloca o strike e a vol."
tags: [fx, delta, premium-adjusted, atm, dns, risk-reversal, butterfly, convencoes]
sources:
  - id: clark2011
    resource: ../fontes/clark-2011-fx-option-pricing.md
  - id: wystup2006
    resource: ../fontes/wystup-2006-fx-options-structured-products.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Convenções de opções de câmbio

## Modelo base
O [Garman-Kohlhagen](../modelos/black-scholes.md) é o Black-Scholes com o **juro estrangeiro** no lugar do dividendo. Para o par CCY1/CCY2 (por exemplo, USD/BRL), o juro doméstico é o da CCY2 (BRL) e o estrangeiro, o da CCY1 (USD).

## Os quatro deltas (Clark, cap. 3)

| Delta | Fórmula (call) | Inclui desconto? | Inclui o prêmio? |
|---|---|---|---|
| Spot, pips | `e^(−r_f T) N(d₁)` | sim | não |
| Forward, pips | `N(d₁)` | não | não |
| Spot, premium-adjusted | `e^(−r_f T) (K/F) N(d₂)` | sim | sim |
| Forward, premium-adjusted | `(K/F) N(d₂)` | não | sim |

**Pips ou premium-adjusted?** Depende da **moeda do prêmio**:
- Prêmio pago na CCY2 → delta em **pips** (ex.: EURUSD, GBPUSD, AUDUSD).
- Prêmio pago na CCY1 → delta **premium-adjusted** (ex.: USDJPY, USDBRL, USDMXN, EURJPY).

Hierarquia aproximada de quem "domina" como moeda de prêmio: USD > EUR > GBP > AUD > NZD > CAD > CHF > escandinavas > CZK, PLN, TRY, MXN > JPY. Na dúvida, confira.[^clark2011]

**Spot ou forward?** Antes de 2008, os pares G10 usavam delta spot até 1 ano e forward depois. Com a crise, o mercado migrou para **delta forward** na construção do smile. As convenções mudam: confira a prática atual.[^clark2011]

**Atenção:** o delta premium-adjusted de uma call **não é monotônico** no strike. Ele sobe e depois cai, então um mesmo delta pode corresponder a dois strikes. A convenção usa o ramo à direita do máximo (é o que [`fx_strike_from_delta`](../codigo/opcoes.py) faz).

## As duas definições de ATM
- **ATMF:** strike = forward. Usado em pares com moedas latino-americanas (BRL, MXN).[^clark2011]
- **ATM DNS (delta-neutral straddle):** o strike em que call e put têm deltas opostos, ou seja, um vega "puro". É o padrão do mercado.
  - Delta em pips: `K = F·e^(+½σ²T)`.
  - Premium-adjusted: `K = F·e^(−½σ²T)`.

## Cotação do smile
Para cada prazo: **ATM**, **risk reversal** 25Δ e 10Δ e **butterfly** (strangle de mercado) 25Δ e 10Δ. Veja [smile e skew](smile-e-skew.md). Exemplo do formato (vols ilustrativas, Clark, tabela 3.4): 1Y com ATM ≈ 16%, RR 25Δ ≈ −9,5%, BF 25Δ ≈ 0,2%.

## Outros detalhes que mudam o preço
- **Datas:** vencimento e entrega seguem regras de calendário dos dois países. O horário de corte (cutoff: Nova York 10h, Tóquio 15h) define o fixing.[^clark2011]
- **Liquidação:** entrega física ou financeira, e entrega adiada, mudam o desconto (Wystup 3.3 e Clark 2.13–2.14).

## Implementação
```python
from opcoes import fx_strike_from_delta, fx_atm_dns_strike, smile_from_quotes
vc, vp = smile_from_quotes(atm=0.09, rr25=-0.015, bf25=0.004)
k25c = fx_strike_from_delta(0.25, S=1.10, T=0.5, rd=0.04, rf=0.02, sigma=vc, cp=1)
k25p = fx_strike_from_delta(-0.25, 1.10, 0.5, 0.04, 0.02, vp, cp=-1, premium_adjusted=True)
katm = fx_atm_dns_strike(1.10, 0.5, 0.04, 0.02, 0.09)
```
Os testes verificam a ida e volta delta → strike → delta nas quatro convenções e o delta zero do ATM DNS.

[^clark2011]: Clark (2011), caps. 1 e 3.
