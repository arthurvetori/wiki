---
type: Trading Rule
title: "Fluxos vêm depois do preço; use-os para medir posicionamento"
description: "Fluxos de equity e FX acompanham o preço ou vêm depois; surtos de fluxo alavancado sem força correspondente do FX e posicionamento extremo antes de choques são úteis."
tags: [fluxos, posicionamento, leveraged, real-money, mxn]
x-wiki-asset-class: [emfx]
x-wiki-trade-types: [fx-direcional]
x-wiki-book-section: "4.9"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 4.9"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Fluxos vêm depois do preço

> **Regra:** **não siga os fluxos** para prever o preço: eles acompanham o preço ou vêm depois. Há duas exceções úteis:
> 1. **Surto de fluxo de contas alavancadas** sem força correspondente em EMFX (z-score do fluxo acima de 1 com z-score de EMFX abaixo de 1): pode antecipar o preço (início de 2016, fim de 2018).
> 2. **Fluxo como proxy de posicionamento** quando uma notícia **muda o consenso**: com posição extrema, opere contra o consenso no primeiro sinal de mudança.

## Exemplo do livro: Trump x AMLO no MXN
- **Eleição de Trump (2016):** as contas alavancadas estavam muito compradas em MXN (z-score perto de 3) e o real money também. O USD-MXN disparou e seguiu subindo por 2 dias, com pico só 2 meses depois. **Comprar USD-MXN depois do evento foi a resposta certa.**
- **Eleição de AMLO (2018):** as contas alavancadas estavam bem menos compradas (reduziram antes do evento) e o real money estava **vendido** em MXN. O USD-MXN subiu pouco no dia seguinte e virou para baixo. **Vender USD-MXN foi a resposta certa.**
- Os dois choques eram negativos para os fundamentos. O posicionamento explica por que o mercado reagiu de formas opostas.

## Outras evidências
- Os ativos da Ásia lideram os fluxos de ações para a Ásia. Mas em 2017 a alta da Ásia **nunca foi confirmada** pelos fluxos, e 2018 foi ruim.
- As CitiFX quants: momentum de 3 a 4 semanas no fluxo alavancado é sinal positivo. Funciona melhor quando o fluxo alavancado e o do real money divergem (o real money tende a seguir depois).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [FX direcional (EM contra USD)](../../trades/fx-direcional.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 4.9.
