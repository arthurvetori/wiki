---
type: Concept
title: "Opções embutidas: callables, putables, conversíveis e OAS"
description: "Callable = título sem opção menos uma call vendida ao emissor; putable = título mais uma put. Exigem modelo de juros, o OAS (spread ajustado pela opção) e duration e convexidade efetivas."
tags: [callable, putable, conversiveis, oas, duration-efetiva, convexidade-negativa]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Opções embutidas e OAS

## Decomposição (cap. 14)
- **Callable:** título sem opção **menos** uma call que o investidor vendeu ao emissor. Vale menos que o título sem opção.
- **Putable:** título sem opção **mais** uma put do investidor. Vale mais.
- **Conversível:** título + call sobre a ação do emissor. Depende da ação, da vol da ação, dos juros, do spread de crédito e das cláusulas de call.[^martellini2003]

## Como precificar
As opções dependem de **taxas futuras**, então é preciso um [modelo de juros](../modelos/comparativo-de-modelos-de-juros.md). As opções são uma árvore binomial ou trinomial calibrada à curva, resolvida de trás para frente (em cada nó, o emissor exerce a call se o valor de continuar passar do preço de call), ou Monte Carlo para dependência de caminho.

## OAS (option-adjusted spread)
O spread **constante** que, somado a todas as taxas curtas do modelo, faz o preço teórico igualar o de mercado.
- Diferente do spread "tradicional", ele **desconta a opção**.
- Com o modelo calibrado à curva soberana, o OAS mede sobretudo **liquidez e crédito**.
- **Depende da vol** assumida: mais vol deixa a call mais cara e o callable mais barato. Assim, o OAS de um callable **cai** com a vol, e o de um putable sobe. Compare OAS só com a mesma premissa de vol. Veja [Use OAS e duration efetiva](../regras/risco/use-oas-e-duration-efetiva-em-callables.md).

## Duration e convexidade efetivas
A duration modificada não serve, porque os fluxos mudam com as taxas. Use reprecificações com a curva deslocada ±Δy, **mantendo o OAS**:
`D_ef = (P₋ − P₊)/(2·P·Δy)`, `C_ef = (P₊ + P₋ − 2P)/(P·Δy²)`.

Callables e [MBS](mbs-e-abs.md) têm **convexidade negativa** quando as taxas caem perto do preço de call: o preço "trava" e não sobe.

## Arbitragem de conversíveis
Hedge funds compram o conversível (opção barata) e vendem a ação em delta para isolar a vol e o crédito.

## Implementação
```python
from renda_fixa import HoLeeTree, oas, effective_duration
tree = HoLeeTree(lambda t: 0.04 + 0.002*t, T=10, steps=100, sigma=0.012)
p_call = tree.price_bond(0.06, call_price=100.0, first_call_step=20)      # callable após 2 anos
oas(99.0, tree, coupon=0.06, call_price=100.0, first_call_step=20)
effective_duration(lambda s: tree.price_bond(0.06, call_price=100.0, first_call_step=20, shift=s), 1e-3)
```
Os testes confirmam três coisas: callable < título sem opção < putable; OAS zero no preço do modelo; e duration e convexidade efetivas do callable menores que as do título sem opção. Código em [`renda_fixa.py`](../codigo/renda_fixa.py).

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), cap. 14.
