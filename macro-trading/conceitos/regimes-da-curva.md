---
type: Concept
title: "Bull/bear steepening e flattening (regimes da curva)"
description: "Os quatro jeitos de a curva mudar de inclinação, conforme os yields caem (bull) ou sobem (bear), e o que cada um costuma dizer sobre política monetária."
tags: [curva, bull-steepening, bear-flattening, bear-steepening, bull-flattening]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
  - id: engstrom2019
    resource: ../fontes/engstrom-sharpe-2019-near-term-forward-spread.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Regimes da curva: bull/bear steepening e flattening

**Definição:** *bull* quer dizer que os yields **caem** (os preços sobem), e *bear*, que os yields **sobem**. O regime é dado pela ponta que **lidera** o movimento.

| Regime | O que acontece | Leitura típica | Bom para |
|---|---|---|---|
| **Bull steepening** | o curto cai mais que o longo | mercado antecipa **cortes** | [steepener](../trades/steepener.md), [receiver](../trades/receiver.md) curto |
| **Bear flattening** | o curto sobe mais que o longo | mercado antecipa **altas** | [flattener](../trades/flattener.md), [payer](../trades/payer.md) curto |
| **Bear steepening** | o longo sobe mais que o curto | inflação, risco fiscal ou **perda de credibilidade** do BC; alta do [prêmio de prazo](term-premium.md) | steepener; evitar duration |
| **Bull flattening** | o longo cai mais que o curto | fuga para qualidade, crescimento fraco ou queda das expectativas de inflação longas | flattener, duration longa |

**Frequências (EUA, 1990–2009, mensal):** bull steepening 27%, bear flattening 22%, bull flattening 21%, bear steepening 15% e misto 15%. Veja [Steepeners e flatteners](../regras/em-rates/steepeners-e-flatteners.md).[^willer2020]

**Por que o curto lidera no ciclo:** a ponta curta mede sobretudo a **expectativa de política monetária**. Engstrom e Sharpe mostram que o spread forward de curto prazo funciona como um "espelho" das expectativas para o Fed.[^engstrom2019] A ponta longa mistura expectativa e prêmio de prazo.

**Em EM:** choques no prêmio de prazo dos EUA tendem a produzir **bear steepening** nas curvas locais. Veja [Alta do prêmio de prazo dos EUA inclina as curvas EM](../regras/curva/term-premium-eua-inclina-curvas-em.md).

[^willer2020]: Willer, Chandran & Lam (2020), seções 6.7–6.8.
[^engstrom2019]: Engstrom & Sharpe (2019), *Financial Analysts Journal* 75(4).
