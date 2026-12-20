---
type: Concept
title: "Processos estocásticos e o lema de Itô"
description: "Markov, Wiener, Wiener generalizado e processos de Itô descrevem como as variáveis evoluem; o lema de Itô dá a dinâmica de qualquer função delas. O preço lognormal e o retorno normal saem daí."
tags: [processos-estocasticos, wiener, ito, lognormal, movimento-browniano]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Processos estocásticos e o lema de Itô

## Hierarquia (cap. 14)
| Processo | Forma | Distribuição em T |
|---|---|---|
| **Markov** | só o presente importa para prever o futuro | — |
| **Wiener** `dz` | drift 0, variância 1 por unidade de tempo | normal, média `x₀`, desvio `√T` |
| **Wiener generalizado** | `dx = a·dt + b·dz` | normal, média `x₀ + aT`, desvio `b√T` |
| **Itô** | `dx = a(x,t)·dt + b(x,t)·dz` | normal só em intervalos curtos |
| **Movimento browniano geométrico** | `dS = μS·dt + σS·dz` | `S_T` **lognormal**; retorno contínuo normal |

**Mercados eficientes na forma fraca** combinam com a propriedade de Markov: o histórico de preços não ajuda a prever.[^hull2022]

## Lema de Itô
Se `x` segue um processo de Itô, uma função `G(x,t)` segue
`dG = (∂G/∂x·a + ∂G/∂t + ½·∂²G/∂x²·b²)·dt + ∂G/∂x·b·dz`.
- Aplicado a `ln S`, mostra que `ln S_T` é normal com média `ln S₀ + (μ − σ²/2)T` e variância `σ²T`.
- É a ferramenta para derivar a equação de Black-Scholes-Merton e a dinâmica de forwards e de taxas.

## Estimar a volatilidade
Desvio-padrão dos log-retornos dividido pela raiz do intervalo (em anos), ignorando os dias sem negociação. Veja [volatilidade histórica](../../opcoes/conceitos/volatilidade-historica.md).

[^hull2022]: Hull (2022), caps. 14 e 15.
