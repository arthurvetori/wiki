---
type: Trading Rule
title: "Faça riding the curve só com curva positiva e sem alta de juros à vista"
description: "Comprar mais longo que o horizonte rende o roll-down se a curva não mudar. Se as taxas subirem, o ganho vira perda e o retorno pode ficar abaixo do papel do prazo exato."
tags: [riding, roll-down, carry, timing]
x-wiki-asset-class: [renda-fixa]
x-wiki-trade-types: [riding-the-curve]
x-wiki-book-section: "8.1.1"
sources:
  - id: martellini2003
    resource: ../../fontes/martellini-2003-fixed-income-securities.md
    title: "Martellini, Priaulet & Priaulet (2003), seção 8.1.1"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Faça riding the curve só com curva positiva e sem alta de juros à vista

> **Regra:** antes de estender o prazo para ganhar roll-down:
> 1. Confirme que a curva é **positivamente inclinada** no trecho.
> 2. Calcule o **ponto de equilíbrio**: quanto a yield pode subir até o ganho de roll-down sumir.
> 3. Só faça o trade se a alta de juros necessária para empatar for **improvável** no horizonte.

## Por que funciona
Com a curva estável, o título "desce" para yields menores e ganha preço. No exemplo do livro, o retorno é de ~6,6% contra 3,9% do papel de 1 ano.[^martellini2003]

## Ressalvas
- É uma aposta implícita de que a curva **não sobe**: tem risco de taxa.
- Em ciclos de alta, a ponta curta sobe e o roll-down some. Veja os [regimes da curva](../../../macro-trading/conceitos/regimes-da-curva.md).
- A literatura mostra que, em média, o carry da curva paga. Veja [Curva inclinada paga para ficar na ponta longa](../../../macro-trading/regras/curva/curva-inclinada-paga-ponta-longa.md).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Riding the yield curve (rolar pela curva)](../../trades/riding-the-curve.md)
<!-- /trades:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), seção 8.1.1.
