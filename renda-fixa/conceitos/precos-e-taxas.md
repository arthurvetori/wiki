---
type: Concept
title: "Preços, yields e taxas (spot, forward, par)"
description: "Um título vale a soma dos fluxos descontados. Daí saem a yield to maturity, as taxas zero (spot), as forwards e a par yield, cada uma com o seu uso e as suas armadilhas."
tags: [preco, yield, taxa-spot, forward, par-yield, convencoes]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Preços, yields e taxas

**Preço = soma dos fluxos descontados**, cada um pela taxa do seu prazo: `P = Σ F_s · B(0,s)`, onde `B(0,s)` é o preço de um zero-cupom que paga 1 em `s`.[^martellini2003]

## A taxonomia das taxas (cap. 2)
| Taxa | O que é | Uso | Cuidado |
|---|---|---|---|
| **Cupom** | taxa contratual sobre a face | define os fluxos | não diz nada sobre o retorno |
| **Current yield** | cupom / preço | rápida | ignora o ganho ou perda até o vencimento |
| **Yield to maturity (YTM)** | taxa **única** que iguala o valor presente ao preço | cotação de mercado | supõe reinvestimento à própria YTM e curva plana; títulos de cupons diferentes têm YTMs diferentes no mesmo prazo (efeito cupom) |
| **Taxa zero (spot)** | taxa de um zero-cupom para cada prazo | **apreçamento correto** | não é observada diretamente: precisa ser extraída (veja [curva zero](curva-zero.md)) |
| **Forward** | taxa entre duas datas futuras, implícita nas zeros: `(z₂t₂ − z₁t₁)/(t₂ − t₁)` | travar taxas, comparar com expectativas | não é previsão (veja [hipótese das expectativas](../../macro-trading/conceitos/hipotese-das-expectativas.md)) |
| **Par yield** | cupom que faz o título valer 100 | base da curva de swaps e do spread de swap | — |

## Convenções que mudam o número
- **Capitalização:** anual, semestral ou contínua (`(1 + y/m)^m = e^z`).
- **Base de dias:** Actual/Actual, Actual/360, 30/360.
- **Preço limpo contra sujo:** a cotação é o **limpo** (sem o cupom corrido); o pagamento é o **sujo** (limpo + accrued).
- **Corporates** costumam ser cotados em **spread** sobre um benchmark: yield = yield do benchmark + spread.

## Implementação
```python
from renda_fixa import bond_price, bond_yield, forward_rate, par_yield
p = bond_price(coupon=0.05, maturity=7, y=0.063, freq=2)
bond_yield(p, 0.05, 7, freq=2)        # -> 0.063
forward_rate(0.03, 1, 0.04, 2)        # -> 0.05
```
Código em [`renda_fixa.py`](../codigo/renda_fixa.py).

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), caps. 1 e 2.
