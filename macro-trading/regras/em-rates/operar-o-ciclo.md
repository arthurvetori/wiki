---
type: Trading Rule
title: "O trade estrutural morreu; opere o ciclo"
description: "O spread dos juros EM sobre o G3 oscila entre 250 e 600 bp sem tendência; o movimento do ciclo (mais de 135 bp) supera muito a compressão estrutural (~7 bp/ano)."
tags: [ciclo, estrutural, spread-g3]
x-wiki-asset-class: [em-rates]
x-wiki-trade-types: [receiver, payer]
x-wiki-book-section: "6.2"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 6.2"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# O trade estrutural morreu; opere o ciclo

> **Regra:** para os grandes EM dos índices, **opere o ciclo de juros**, não a compressão estrutural contra o G3. O trade estrutural ainda vale para alguns **países de fronteira**. Nesse caso, prefira países com **juros reais anormalmente altos** e dívida sob controle.

## Evidência
- O spread médio dos swaps de 10 anos de EM sobre o G3 oscila numa faixa de **250 a 600 bp**. Os topos em momentos de estresse são cada vez mais baixos, mas não há fundos cada vez mais baixos.
- Movimento médio do pico ao fundo no ciclo: **mais de 135 bp**. Queda estrutural: **~7 bp/ano** (12 anos). Ignorar o ciclo sai caro.
- "Tudo começa, e às vezes termina, com o Fed."

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Receiver (receber juros)](../../trades/receiver.md), [Payer (pagar juros)](../../trades/payer.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 6.2.
