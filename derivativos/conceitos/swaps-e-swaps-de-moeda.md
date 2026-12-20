---
type: Concept
title: "Swaps de juros e de moeda (e swaps não padrão)"
description: "Swaps são carteiras de forwards: o de juros troca fixo por flutuante sem troca de principal; o de moeda troca principal e juros em duas moedas. Swaps não padrão exigem ajustes de convexidade, timing ou quanto."
tags: [swaps, swap-de-moeda, ois, cms, swaps-nao-padrao]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Swaps de juros e de moeda (e swaps não padrão)

## Swaps de juros e de moeda (cap. 7)
- **Juros:** paga fixo e recebe flutuante (ou o contrário) sobre um nocional, **sem** troca de principal. Transforma dívida ou aplicação de fixa em flutuante, e vice-versa.
- **Moeda:** troca juros **e principal** em duas moedas. Os principais são trocados no início e no fim. Transforma uma dívida (ou aplicação) numa moeda em outra.
- **Avaliação:** os dois são **carteiras de forwards**. Projete os fluxos pelas forwards de juros e de câmbio de hoje e desconte.[^hull2022]

## Swaps revisitados (cap. 34)
- A maioria dos swaps é avaliada supondo que a taxa de referência será igual à sua **forward** e descontando.
- **Exigem ajuste** ([convexidade, timing, quanto](ajustes-de-convexidade-timing-quanto.md)): CMS, pagamentos em data diferente da observação, taxa de uma moeda paga em outra.
- **Com opções embutidas:** o *accrual swap* é um swap mais uma carteira de opções binárias diárias; o **swap cancelável** é um swap mais uma swaption Bermuda.
- **Equity swaps:** retorno de um índice contra taxa fixa ou flutuante.
- O caso **Procter & Gamble / Bankers Trust** (swap alavancado) aparece entre os desastres do cap. 37.

Veja também [swaps](../../renda-fixa/conceitos/swaps.md) em renda fixa e [asset swap](../../macro-trading/trades/asset-swap.md) em macro-trading.

[^hull2022]: Hull (2022), caps. 7 e 34.
