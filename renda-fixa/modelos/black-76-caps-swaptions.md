---
type: Concept
title: "Black-76 para opções sobre futuros, caps, floors e swaptions"
description: "O padrão de mercado para opções de juros vanilla: cada forward (ou taxa swap forward) é tratada como lognormal. Não é um modelo de curva, mas é a língua de cotação e a referência de calibração."
tags: [modelos, black-76, caps, floors, swaptions, opcoes-de-juros]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Black-76 para caps, floors e swaptions

**Por que Black-76 (cap. 15):** o mercado de opções de juros cresceu antes dos modelos de curva sofisticados. Os praticantes adotaram o modelo de Black (1976), que é simples e tratável, e ele virou a **referência de cotação e hedge**. Também é usado para calibrar outros modelos, os chamados "modelos de mercado" (LMM/BGM).[^martellini2003]

## Instrumentos
| Instrumento | Payoff | Fórmula |
|---|---|---|
| **Caplet** | `δ·max(L − K, 0)`, pago no fim do período | `δ·B(0,T_pag)·Black(F, K, T_fix, σ)` |
| **Cap / floor** | soma de caplets / floorlets | soma das parcelas, cada uma com a sua vol (ou uma vol "flat") |
| **Collar** | cap comprado + floor vendido | protege contra alta e financia com a renúncia à queda |
| **Swaption payer / receiver** | direito de entrar num swap pagando / recebendo fixo `K` | `Anuidade × Black(S_fwd, K, T_exp, σ)` |
| **Opção sobre futuro** | sobre o preço do futuro | Black com o futuro como forward |

## Paridades úteis
- **Cap − floor = swap** (FRA a FRA).
- **Payer − receiver = swap forward** (com o mesmo strike). No ATM, payer = receiver.

## Trade-offs
| Prós | Contras |
|---|---|
| simples, rápido, fórmulas fechadas | cada forward tem a sua distribuição: modelos **inconsistentes entre si** (cap e swaption usam hipóteses incompatíveis) |
| é a "língua" das cotações de vol | lognormal: não lida com juros perto de zero ou negativos (o mercado migrou para vol **normal** / Bachelier e para o SABR deslocado) |
| base para calibrar outros modelos | não precifica exóticos dependentes de caminho ou da correlação entre taxas |

Para o smile de swaptions, o padrão é o [SABR](../../opcoes/modelos/sabr.md). Para a lógica geral do Black-Scholes, veja [Black-Scholes](../../opcoes/modelos/black-scholes.md).

## Usos (cap. 15)
- Caps protegem um tomador de dívida flutuante contra alta, e floors, um investidor contra queda.
- Swaptions hedgeiam uma dívida futura, a opção de cancelamento de um swap ou callables (uma swaption receiver replica a opção de call do emissor).

## Implementação
```python
from renda_fixa import caplet, swaption
caplet(F=0.04, K=0.045, T_fix=2.0, accrual=0.5, df_pay=0.92, sigma=0.25)
swaption(F_swap=0.035, K=0.035, T_exp=1.0, annuity=4.2, sigma=0.20, payer=True)
```
Os testes verificam cap − floor = FRA e payer = receiver no ATM. Código em [`renda_fixa.py`](../codigo/renda_fixa.py).

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), cap. 15.
