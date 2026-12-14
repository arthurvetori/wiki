---
type: Trading Rule
title: "Alta de juros de emergência funciona se a moeda já estiver barata"
description: "Altas de emergência valorizam o FX por cerca de 10 dias e depois o estabilizam; só funcionam se a moeda já desvalorizou muito (mais de 30 desvios-padrão diários em 100 dias) e está barata pelo REER."
tags: [alta-emergencial, banco-central, reer, carry]
x-wiki-asset-class: [emfx]
x-wiki-trade-types: [fx-direcional, carry-trade]
x-wiki-book-section: "5.3"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 5.3"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Alta de juros de emergência

> **Regra:** **compre a moeda depois de uma alta de juros de emergência se ela estiver barata** (REER abaixo da média de 8 anos). Se for um país grande, **venda o USD** em vez de comprar a moeda contra o índice EMFX, porque o contágio positivo se espalha.

## Evidência
- Com **uma única alta**: a moeda sobe forte por ~**10 dias**, devolve o ganho e fica estável no nível de antes da alta. O investidor pelo menos ganha o carry alto.
- Quando é preciso **uma segunda alta**: a reação à primeira é mínima (dura 1 dia) e vender USD logo depois perde muito.
- **Como saber se a alta vai funcionar:** nos casos de alta única, a moeda tinha caído **mais de 30 desvios-padrão diários em 100 dias** antes da alta. Quando foi preciso uma segunda alta, a queda prévia foi bem menor: a moeda ainda não estava barata.
- Moedas **baratas** (6 casos): a alta continua e o pico do USD já passou. Moedas **caras** (8 casos): cuidado. "Não faça a chamada de emergência cedo demais."

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [FX direcional (EM contra USD)](../../trades/fx-direcional.md), [Carry trade em FX](../../trades/carry-trade.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 5.3.
