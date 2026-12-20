---
type: Concept
title: "Exercício antecipado de opções americanas"
description: "Exercer antes do vencimento só compensa quando o ganho de juros ou dividendos supera o valor de proteção (o valor-tempo) que se abandona. Calls sem dividendos nunca devem ser exercidas antes."
tags: [americanas, exercicio-antecipado, binomial, dividendos]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Exercício antecipado

**Regra geral (Natenberg, cap. 16):** exercer cedo troca a opção pela posição no ativo. Você ganha o **carrego** (juros sobre o strike numa put, ou o dividendo numa call) e perde o **valor de proteção**, a parte do valor-tempo que vem da volatilidade. Só exerça quando o carrego superar essa proteção.[^natenberg2015]

| Caso | Exercer antes? |
|---|---|
| Call sobre ação **sem** dividendo | **nunca**: a call americana vale o mesmo que a europeia |
| Call sobre ação **com** dividendo | talvez, logo antes da data ex, se o dividendo superar o valor-tempo da put de mesmo strike |
| Put sobre ação, muito dentro do dinheiro | talvez: recebe K hoje e ganha juros sobre ele |
| Opções sobre **futuros** com liquidação por ajuste diário | em geral não compensa |
| Opções sobre futuros com liquidação no estilo ação | puts e calls muito dentro do dinheiro podem ser exercidas cedo |

**Fatores que favorecem o exercício:** opção muito dentro do dinheiro (delta perto de 1), juros altos, vol baixa, pouco prazo e dividendo grande.

## Como precificar
Não há fórmula fechada simples. Usa-se a [árvore binomial](../modelos/binomial.md) (comparando, em cada nó, o valor de continuar com o de exercer), PDEs (diferenças finitas com condição de exercício) ou aproximações analíticas (Barone-Adesi–Whaley, Bjerksund–Stensland).

## Implementação
```python
from opcoes import crr_price, bs_price
crr_price(100, 100, 1, 0.05, 0.0, 0.2, cp=-1, steps=1000, american=True)   # put americana
bs_price(100, 100, 1, 0.05, 0.0, 0.2, cp=-1)                                 # europeia, mais barata
```
Os testes mostram que a put americana vale mais que a europeia com juros positivos e que a call americana sem dividendo vale o mesmo que a europeia.

[^natenberg2015]: Natenberg (2015), cap. 16.
