---
type: Concept
title: "Vasicek e CIR (modelos de equilíbrio da taxa curta)"
description: "Dois modelos de um fator com reversão à média e fórmula fechada para zero-cupons. O Vasicek é gaussiano (permite taxas negativas); o CIR tem vol proporcional a √r (taxas positivas)."
tags: [modelos, vasicek, cir, taxa-curta, reversao-a-media, afim]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Vasicek e CIR

| | Vasicek (1977) | Cox-Ingersoll-Ross (1985) |
|---|---|---|
| Dinâmica | `dr = a(b − r)dt + σ dW` | `dr = a(b − r)dt + σ√r dW` |
| Distribuição de r | normal | qui-quadrado não central |
| Taxas negativas | possíveis | impossíveis (se `2ab ≥ σ²`, nem chega a zero) |
| Vol | constante | cresce com o nível da taxa |
| Zero-cupom | `A(T)·e^(−B(T)·r)` (afim) | `A(T)·e^(−B(T)·r)` (afim) |

**Parâmetros:** `a` é a velocidade de reversão, `b` o nível de longo prazo e `σ` a vol. Ambos geram as formas típicas de curva (crescente, decrescente, com corcova), conforme `r` esteja abaixo ou acima de `b`.[^martellini2003]

## Trade-offs
| Prós | Contras |
|---|---|
| fórmulas fechadas para zero-cupons (e opções no Vasicek) | **não fitam a curva de hoje** (modelos de equilíbrio) |
| parâmetros com significado econômico | um fator: taxas perfeitamente correlacionadas |
| bons para cenários, ALM e ensino | Vasicek: taxas negativas (vistas como defeito em 2003, hoje como recurso) |

**Extensões:** Hull-White ("Vasicek estendido", com `θ(t)` para fitar a curva) e CIR++. Os mesmos modelos aparecem no cap. 6 como formas alternativas de modelar a curva zero para hedge.

**Ligação com macro-trading:** os modelos **afins** de vários fatores (como o ACM) são os usados para separar expectativa e prêmio de prazo. Veja [como medir o prêmio de prazo](../../macro-trading/conceitos/medir-term-premium.md).

## Implementação
```python
from renda_fixa import vasicek_zcb, cir_zcb
vasicek_zcb(r0=0.03, a=0.3, b=0.05, sigma=0.01, T=10)
cir_zcb(r0=0.03, a=0.3, b=0.05, sigma=0.05, T=10)
```
O CIR é calculado em logaritmo para evitar instabilidade quando `σ` é pequeno. Os testes verificam o limite sem vol (`e^(−bT)` com `r₀ = b`) e a proximidade entre CIR e Vasicek com a mesma variância local. Código em [`renda_fixa.py`](../codigo/renda_fixa.py).

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), cap. 12.2.
