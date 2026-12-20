---
type: Concept
title: "Ajustes de convexidade, timing e quanto"
description: "Supor que a variável terminará na sua forward e descontar à taxa de hoje só é correto para vanillas. Quando o payoff depende de uma yield, é pago em outra data ou em outra moeda, a forward precisa de ajuste."
tags: [convexidade, timing, quanto, cms, futuros-de-juros, numerario]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Ajustes de convexidade, timing e quanto

## A regra do "forward e desconte" (cap. 30)
Para caps, swaptions e bond options vanilla, é correto supor que o valor esperado da variável é a sua **forward** e descontar à taxa zero de hoje (pelo numerário certo). Fora disso, não é.[^hull2022]

| Ajuste | Quando | Sentido |
|---|---|---|
| **Convexidade** | o payoff depende de uma **yield** (ou taxa swap, como no CMS) e não de um preço | a yield esperada fica **acima** da forward (o preço é convexo na yield) |
| **Timing** | a variável é observada em `T` e paga em `T*` ≠ do período natural | ajusta pela correlação entre a variável e o desconto |
| **Quanto** | a variável é de uma moeda, o pagamento em outra | ajusta por `ρ·σ_variável·σ_câmbio` |

## Futuros contra forwards de juros (cap. 6)
Por causa do ajuste diário, a taxa do **futuro** fica acima da taxa **forward**. No modelo de Ho-Lee, a forward ≈ taxa do futuro − ½σ²·t₁·t₂. O ajuste cresce com o **quadrado** do prazo e pesa nos vencimentos longos.

## Implementação
```python
from derivativos import futures_convexity_adjustment
futures_convexity_adjustment(futures_rate=0.06, sigma=0.012, t1=8, t2=8.25)
```
Código em [`derivativos.py`](../codigo/derivativos.py).

[^hull2022]: Hull (2022), caps. 6 e 30.
