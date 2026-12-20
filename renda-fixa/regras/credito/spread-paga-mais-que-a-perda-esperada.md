---
type: Trading Rule
title: "O spread de crédito paga bem mais que a perda esperada"
description: "As probabilidades de default implícitas nos spreads são muitas vezes maiores que as históricas (no exemplo do livro, mais de 10× para um A). Carregar crédito IG tende a pagar, mas o prêmio é compensação por perdas em recessão."
tags: [credito, spread, default, premio-de-risco, perda-esperada]
x-wiki-asset-class: [renda-fixa]
x-wiki-trade-types: [derivativos-de-credito]
x-wiki-book-section: "13.2.4"
sources:
  - id: martellini2003
    resource: ../../fontes/martellini-2003-fixed-income-securities.md
    title: "Martellini, Priaulet & Priaulet (2003), seção 13.2.4"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# O spread de crédito paga bem mais que a perda esperada

> **Regra:** trate o spread de crédito como **perda esperada + prêmio de risco + liquidez**. Para crédito de boa qualidade, a maior parte do spread é prêmio, então **carregar crédito tende a pagar** no longo prazo. Mas:
> - dimensione pela perda numa **recessão**, quando defaults e spreads sobem juntos;
> - compare emissores pelo **spread sobre swap** (prêmio específico).

## Evidência (exemplo do livro)
Um título A com 50 bp de spread e recuperação de 10% implica ~0,56% de probabilidade de default ao ano. A taxa histórica (S&P, 1999) era ~0,04%.[^martellini2003]

## Por que funciona
As probabilidades implícitas são **ajustadas ao risco**: o default é mais provável quando a economia piora e as carteiras caem, então o investidor exige prêmio. Também há um efeito de **liquidez**.

## Ressalvas
- Em high yield, a perda esperada é uma parte maior do spread.
- No livro de Willer, o carry em crédito EM ainda funciona. Veja [carry e momentum em crédito](../../../macro-trading/regras/em-credit/carry-e-momentum-credito.md).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Derivativos de crédito (CDS, CLN, TRS, opções de spread)](../../trades/derivativos-de-credito.md)
<!-- /trades:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), seção 13.2.4.
