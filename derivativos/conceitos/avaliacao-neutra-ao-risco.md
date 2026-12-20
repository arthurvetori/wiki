---
type: Concept
title: "Avaliação neutra ao risco, Black-Scholes-Merton e martingales"
description: "Uma carteira sem risco de derivativo mais ativo deve render a taxa livre de risco; daí sai a avaliação neutra ao risco, que não depende do retorno esperado do ativo. Com numerários adequados, ela se generaliza para juros estocásticos."
tags: [neutralidade-ao-risco, binomial, black-scholes-merton, martingale, numerario]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Avaliação neutra ao risco, Black-Scholes-Merton e martingales

## A ideia (caps. 13 e 15)
1. Monte uma carteira com a opção e **Δ** unidades do ativo que seja **sem risco** num intervalo curto.
2. Sem arbitragem, ela rende a **taxa livre de risco**.
3. As probabilidades reais e o retorno esperado do ativo **somem** do preço.
4. **Avaliação neutra ao risco:** finja que todos os ativos rendem `r`, calcule o payoff esperado e desconte a `r`. A resposta vale no mundo real também.[^hull2022]

Na árvore binomial: `p = (e^(rΔt) − d)/(u − d)`. Em tempo contínuo, a equação diferencial de Black-Scholes-Merton e as fórmulas de call e put. Veja [Black-Scholes](../../opcoes/modelos/black-scholes.md) e [binomial](../../opcoes/modelos/binomial.md).

## Extensões
- **Dividendos:** desconte o VP dos dividendos do preço. Para índices e moedas, use o yield `q` (moeda: `q` = juro externo).
- **Futuros:** um futuro se comporta como um ativo com yield igual a `r`. Daí sai o **modelo de Black (1976)**.
- **Opções de funcionários (cap. 16):** vida esperada no lugar do prazo, barreiras de exercício e o escândalo do *backdating*.

## Martingales e numerários (cap. 28)
- **Preço de mercado do risco** λ: o excesso de retorno de um derivativo = λ × sua volatilidade.
- **Medida martingale equivalente:** para qualquer ativo-numerário `g`, existe uma medida em que `f/g` é um **martingale** para todo preço `f`.
- Escolher bem o numerário simplifica: um zero-cupom (medida **forward**) justifica o Black para opções de juros; uma anuidade justifica o Black para swaptions; o próprio ativo valoriza opções de troca (Margrabe).

[^hull2022]: Hull (2022), caps. 13, 15–18 e 28.
