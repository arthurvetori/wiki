---
type: Trading Rule
title: "MBS: modele o caminho dos juros e o pré-pagamento"
description: "O valor de um MBS depende de como os juros chegaram até hoje (burnout) e de quanto as pessoas vão refinanciar. Use Monte Carlo com um modelo de pré-pagamento e trate a convexidade negativa como risco central."
tags: [mbs, pre-pagamento, monte-carlo, convexidade-negativa, burnout]
x-wiki-asset-class: [renda-fixa]
x-wiki-trade-types: [derivativos-de-credito]
x-wiki-book-section: "17"
sources:
  - id: martellini2003
    resource: ../../fontes/martellini-2003-fixed-income-securities.md
    title: "Martellini, Priaulet & Priaulet (2003), seção 17"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# MBS: modele o caminho dos juros e o pré-pagamento

> **Regra:**
> - Precifique MBS por **Monte Carlo** de trajetórias de juros com um **modelo de pré-pagamento** que dependa do incentivo a refinanciar e do **burnout**.
> - Meça o risco pela duration e convexidade **efetivas** e pelo OAS.
> - Trate **IO e PO** como apostas fortes em pré-pagamento: PO ganha com pré-pagamento rápido, e IO perde.

## Por que funciona
O pré-pagamento acelera quando os juros caem, o pior momento para reinvestir. Isso cria **convexidade negativa**. Como os refinanciadores ágeis saem primeiro, o pool fica mais "lento" com o tempo: o preço depende do caminho dos juros.[^martellini2003]

## Ressalvas
- Os modelos de pré-pagamento erram em mudanças de regime (crédito imobiliário, regras de refinanciamento).
- Os ABS são bem menos expostos a pré-pagamento: o risco principal é o de crédito e o da estrutura de reforço. Veja [MBS e ABS](../../conceitos/mbs-e-abs.md).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Derivativos de crédito (CDS, CLN, TRS, opções de spread)](../../trades/derivativos-de-credito.md)
<!-- /trades:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), seção 17.
