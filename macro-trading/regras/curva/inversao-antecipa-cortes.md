---
type: Trading Rule
title: "Inversão da curva antecipa cortes: prepare o steepener"
description: "Quando o 10y-3m ou o spread forward de curto prazo fica negativo, o mercado já precifica cortes e a recessão fica mais provável. É a janela para montar steepeners e receivers curtos."
tags: [curva, inversao, recessao, steepener, bull-steepening, ciclo]
x-wiki-asset-class: [em-rates]
x-wiki-trade-types: [steepener, receiver]
sources:
  - id: estrella1996
    resource: ../../fontes/estrella-mishkin-1996-curva-recessao.md
    title: "Estrella & Mishkin (1996)"
  - id: engstrom2019
    resource: ../../fontes/engstrom-sharpe-2019-near-term-forward-spread.md
    title: "Engstrom & Sharpe (2019)"
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seções 6.7-6.8"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Inversão da curva antecipa cortes: prepare o steepener

> **Regra:** acompanhe o **10y-3m** e o **spread forward de curto prazo** (a forward de 3 meses daqui a 6 trimestres menos a T-bill de hoje). Se ficarem negativos, o mercado está precificando **cortes**, e a probabilidade de recessão em 2 a 6 trimestres sobe. Nessa fase, comece a migrar de flatteners para [steepeners](../../trades/steepener.md) e [receivers](../../trades/receiver.md) na ponta curta. É o **bull steepening** que costuma vir com o primeiro corte.

## Por que funciona
- A curva invertida mostra que o mercado espera que o BC **corte** juros, em geral porque prevê desaceleração.[^engstrom2019]
- Quando os cortes chegam, a ponta curta cai mais que a longa, e a curva **desinverte e inclina**.

## Evidência
- Estrella e Mishkin (1996): o 10y-3m prevê recessões nos EUA de 2 a 6 trimestres à frente melhor que outros indicadores (dados de 1960–1995).[^estrella1996]
- Engstrom e Sharpe (2019): o spread forward de curto prazo domina o 2s10s como preditor.[^engstrom2019]
- Willer et al. (2020): o 2s10s começa a abrir **alguns meses antes do primeiro corte**. Bull steepening é o movimento de curva mais frequente nos EUA (27% dos meses entre 1990 e 2009).[^willer2020]

## Como usar em EM
- A recessão nos EUA tende a levar a cortes no mundo todo. Veja [Recessão nos EUA: receba juros EM](../macro-global/recessao-eua-receber-em.md).
- Os melhores steepeners locais combinam **ciclo local de corte** com UST se desvalorizando (regra do livro).

## Ressalvas
- O sinal tem defasagem longa e variável. Montar o steepener cedo demais custa carry, porque a curva invertida tem carry negativo para quem recebe o curto.
- O 2s10s pode inverter só por prêmio de prazo baixo. Por isso, use o 10y-3m ou o spread forward curto.
- A evidência é dos EUA. Em EM, o ciclo local e o risco-país podem dominar.
- Amostra pequena: poucas recessões desde 1960.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Steepener (aposta na inclinação da curva)](../../trades/steepener.md), [Receiver (receber juros)](../../trades/receiver.md)
<!-- /trades:auto -->

[^estrella1996]: Estrella & Mishkin (1996), *FRBNY Current Issues in Economics and Finance* 2(7).
[^engstrom2019]: Engstrom & Sharpe (2019), *Financial Analysts Journal* 75(4), 37–49.
[^willer2020]: Willer, Chandran & Lam (2020), seções 6.7–6.8.
