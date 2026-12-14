---
type: Trading Rule
title: "Curvas de crédito: o steepener muda de sinal com CDS de 1 ano em 200-300 bp"
description: "O steepener de CDS é pessimista abaixo de ~200-300 bp no CDS de 1 ano e otimista acima; vender crédito na inversão não funciona. Prefira vender proteção depois de picos em países sem curva invertida."
tags: [cds, curva-de-credito, inversao, turquia, brasil-2008]
x-wiki-asset-class: [em-credit]
x-wiki-trade-types: [cds-curva]
x-wiki-book-section: "9.10"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 9.10"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Curvas de crédito

> **Regra:**
> - Um **steepener de crédito** (1s10s) é uma posição **pessimista** quando o **CDS de 1 ano está abaixo de ~200 a 300 bp** e vira **otimista** quando passa de ~300 bp. O limite é impreciso: inverter a curva é uma arte.
> - **Não** venda um crédito só porque a curva inverteu. Defaults são raros demais (a Turquia **não** deu default em 2008).
> - Por outro lado, um default **sem** inversão é ainda mais raro. **Venda proteção (CDS) depois de picos em países cuja curva não inverteu.**

## Exemplo do livro: Brasil contra Turquia (2008)
- O **Brasil** era uma compra mais fácil: a curva nunca inverteu. O CDS de 1 ano acima de 500 bp refletia aversão a risco, não risco de default.
- Diferença em relação à curva de juros: os BCs cortam juros ao menor sinal, mas os governos lutam muito para não dar default.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Curva de CDS (steepener e flattener de crédito)](../../trades/cds-curva.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 9.10.
