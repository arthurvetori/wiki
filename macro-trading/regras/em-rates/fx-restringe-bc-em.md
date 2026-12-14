---
type: Trading Rule
title: "FX como restrição do BC EM: o repasse cambial"
description: "O repasse do câmbio para a inflação é a maior diferença entre EM e G10; onde juros sobem com aversão a risco, não é coerente estar otimista com juros e pessimista com a moeda."
tags: [pass-through, fx, inflacao, taylor]
x-wiki-asset-class: [em-rates, emfx]
x-wiki-trade-types: [receiver, payer]
x-wiki-book-section: "6.10-6.11"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 6.10-6.11"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# FX como restrição do banco central EM

> **Regra:** nos países em que os juros sobem com a aversão a risco, **juros e USD-EMFX andam juntos**. Ficar otimista com os juros e pessimista com o câmbio ao mesmo tempo **não é coerente**. Se o câmbio enfraquecer demais, **os ciclos de corte acabam antes da hora**.

## Por que o repasse é maior em EM
- Economias pequenas e abertas, com muitos importados na cesta do CPI.
- Alimentos e energia (cotados em USD) pesam mais. No Peru, alimentos são ~30% do CPI. No G3, dominam os serviços.
- Herança psicológica: o câmbio foi usado como âncora contra a inflação nos anos 1990.
- EMFX é mais volátil em crises.

## Regra de Taylor adaptada para EM
- Peso **maior na inflação** (metas de inflação, sem mandato duplo, menos credibilidade).
- Pode ajudar incluir o **FX** como variável separada (também por estabilidade financeira).
- O Fed afeta os BCs EM de forma **indireta**, sobretudo pelo canal do câmbio. Cortes em EM durante altas do Fed são raros, mas acontecem em ciclos "benignos" do Fed (o de 2015–2018 foi lento de forma atípica).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Receiver (receber juros)](../../trades/receiver.md), [Payer (pagar juros)](../../trades/payer.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seções 6.10–6.11 e 6.13.
