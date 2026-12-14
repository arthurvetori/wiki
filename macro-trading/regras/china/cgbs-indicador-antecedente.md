---
type: Trading Rule
title: "CGBs: juros chineses como indicador antecedente"
description: "Os juros chineses seguem o ciclo chinês com atraso e muitas vezes antecedem os juros americanos, sobretudo nos fundos."
tags: [china, cgb, nd-irs, li-keqiang, ust]
x-wiki-asset-class: [em-rates]
x-wiki-trade-types: [receiver, payer]
x-wiki-book-section: "3.7"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 3.7"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# CGBs: juros chineses como indicador antecedente

> **Regra:** (1) opere os juros chineses de acordo com o **ciclo de atividade chinês**, porque eles reagem com atraso. (2) Use os **CGBs como indicador antecedente dos UST**, sobretudo para achar **fundos** de juros americanos. "Os CGBs são os JGBs do novo milênio."

## Por que funciona
- O PBOC é bem ortodoxo: o afrouxamento começa ~6 meses depois que a atividade desacelera. O **ND-IRS de 5 anos** tem correlação forte com o **índice Li Keqiang**.
- Os juros chineses são mais voláteis que os americanos, o que sugere que o crescimento chinês é mais volátil do que o PIB oficial mostra.

## Exemplos do livro
- **2009:** os juros pararam de cair na China antes de fazer fundo nos EUA.
- **Taper tantrum:** a China antecedeu, mas cerca de um ano antes (cedo demais para operar). Em **2016**, antecedeu em ~6 meses.
- **Março de 2018:** a forte alta dos CGBs indicou que a venda dos UST no início de 2018 estava muito madura.
- Um fundo nos juros chineses também costuma ser bom para as ações chinesas.

## Ferramenta
- Os resíduos de uma regressão móvel de 52 semanas dos juros chineses contra os americanos ajudam a marcar viradas nos juros chineses.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Receiver (receber juros)](../../trades/receiver.md), [Payer (pagar juros)](../../trades/payer.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 3.7.
