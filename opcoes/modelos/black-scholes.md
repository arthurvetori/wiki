---
type: Concept
title: "Black-Scholes, Garman-Kohlhagen e Black-76"
description: "O modelo de referência: preço lognormal com vol constante, sem arbitragem por hedge dinâmico. As variantes para dividendos, câmbio e futuros mudam só o carrego."
tags: [modelos, black-scholes, garman-kohlhagen, black-76, lognormal]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
  - id: clark2011
    resource: ../fontes/clark-2011-fx-option-pricing.md
  - id: classicos
    resource: ../fontes/artigos-classicos-de-modelos.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Black-Scholes, Garman-Kohlhagen e Black-76

**Hipótese:** o ativo segue `dS = (r − q)S dt + σ S dW` com σ constante. Uma carteira de opção mais delta do ativo é localmente sem risco, então rende o juro livre de risco. Daí sai a equação diferencial e a fórmula fechada.

## Fórmula geral
```
F  = S·e^((r−q)T)
d₁ = [ln(F/K) + ½σ²T] / (σ√T),   d₂ = d₁ − σ√T
V  = cp · e^(−rT) · [F·N(cp·d₁) − K·N(cp·d₂)]       (cp = +1 call, −1 put)
```

| Variante | `q` é | Uso |
|---|---|---|
| Black-Scholes-Merton | dividend yield contínuo | ações e índices |
| **Garman-Kohlhagen (1983)** | **juro da moeda estrangeira** | opções de câmbio |
| **Black-76** | forward/futuro direto (`F` dado, desconto `df`) | opções sobre futuros, swaptions, caps |

## Interpretação
- `N(d₂)` é a probabilidade, neutra ao risco, de terminar dentro do dinheiro (call).
- `N(d₁)` é o delta forward (em pips).
- O preço depende da vol **apenas** pela variância total `σ²T`.
- Regra de bolso: call ATM-forward ≈ `0,4 · e^(−rT) · F · σ√T`, porque `1/√(2π) ≈ 0,4`.

## Pontos fortes e fracos
| Forte | Fraco |
|---|---|
| fórmula fechada, gregas analíticas | uma vol só: não explica o smile |
| "língua franca": o mercado cota em vol implícita de Black-Scholes | assume negociação contínua e sem custos |
| robusto como ferramenta de hedge com a vol certa | caudas finas; erra exóticos dependentes do smile |

Natenberg resume: o modelo é um ponto de partida. Cada hipótese violada (cap. 23) pede um ajuste. Veja o [comparativo](comparativo-de-modelos.md).

## Implementação
```python
from opcoes import bs_price, black76_price, bs_greeks
bs_price(100, 100, 1.0, 0.05, 0.0, 0.20, cp=1)     # 10.4506 (valor clássico de referência)
bs_price(5.0, 5.2, 0.5, 0.11, 0.045, 0.15, cp=1)   # Garman-Kohlhagen: USD/BRL, r=CDI, q=juro do USD
```
Os testes verificam o valor de referência, a paridade put-call, a equivalência com o Black-76 e as gregas contra diferenças finitas. Código em [`opcoes.py`](../codigo/opcoes.py).

[^natenberg2015]: Natenberg (2015), caps. 5, 18 e 23.
[^clark2011]: Clark (2011), cap. 2.
