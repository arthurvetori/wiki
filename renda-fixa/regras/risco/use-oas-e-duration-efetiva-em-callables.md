---
type: Trading Rule
title: "Em títulos com opção, use OAS e duration efetiva (e fixe a premissa de vol)"
description: "Yield e duration modificada não servem para callables, putables e MBS. Compare pelo OAS e meça o risco pela duration e convexidade efetivas, sempre com a mesma premissa de volatilidade."
tags: [callable, oas, duration-efetiva, convexidade-negativa, volatilidade]
x-wiki-asset-class: [renda-fixa]
x-wiki-trade-types: [swaption]
x-wiki-book-section: "14.1.3-14.1.4"
sources:
  - id: martellini2003
    resource: ../../fontes/martellini-2003-fixed-income-securities.md
    title: "Martellini, Priaulet & Priaulet (2003), seção 14.1.3-14.1.4"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Em títulos com opção, use OAS e duration efetiva (e fixe a premissa de vol)

> **Regra:**
> 1. Precifique com um modelo de juros calibrado à curva (árvore ou Monte Carlo).
> 2. Compare títulos pelo **OAS**, não pelo spread de yield.
> 3. Meça o risco pela **duration e convexidade efetivas** (reprecificação com a curva ±Δy e o OAS fixo).
> 4. Use a **mesma vol** em todas as comparações: o OAS de um callable cai quando a vol sobe.

## Por que funciona
Os fluxos de um título com opção mudam com as taxas. A yield e a duration modificada supõem fluxos fixos.[^martellini2003]

## Ressalvas
- O OAS depende do modelo e da vol. Dois desks podem achar OAS diferentes para o mesmo título.
- Perto do preço de call, a convexidade fica **negativa**: o título perde mais na alta de juros do que ganha na queda. Veja [opções embutidas](../../conceitos/opcoes-embutidas-e-oas.md).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Swaptions](../../trades/swaption.md)
<!-- /trades:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), seção 14.1.3-14.1.4.
