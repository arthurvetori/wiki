---
type: Trading Rule
title: "Siga o PBOC pelo fixing do CNY"
description: "Desvios do fixing do CNY em relação ao modelo do mercado (cerca de 10 bp em média móvel de 5 dias) costumam inverter a direção da moeda; em geral, opere a favor do PBOC."
tags: [china, cny, cnh, pboc, fixing]
x-wiki-asset-class: [emfx]
x-wiki-trade-types: [fx-direcional, opcoes-fx]
x-wiki-book-section: "3.6"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 3.6"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Siga o PBOC pelo fixing do CNY

> **Regra:** quando o **fixing diário do CNY** se desvia do valor que a cesta implica (o mercado prevê errado) por ~**10 bp** na média móvel de 5 dias, em geral contra a direção recente do USD, é o PBOC sinalizando que quer mudar a direção ou o ritmo. **Opere a favor do sinal.** Em tempos normais, o jogo é antecipar o PBOC, não brigar com ele.

## Sinais complementares
- **CNH 12 meses mais de 5% mais fraco que o CNY spot** marcou o fim de altas do USD-CNY no passado. É sinal de posicionamento esticado (para horizontes longos, ajuste pelo diferencial de juros).
- Para apostas **contra** a China, prefira o **CNH** (mais volátil, enfraquece mais que o CNY). Quando a fraqueza ficar extrema, a aposta **a favor** do CNY também deve ser feita no CNH.
- O CNY **acelera a força do USD contra EMFX**: EUR mais fraco leva a USD-CNY mais alto, o que leva a EMFX mais fraco. Isso acontece pelos fundamentos (demanda por commodities, competição nas exportações) e pela psicologia do mercado.

## Exemplo do livro: a desvalorização de agosto de 2015
- Em **11/08/2015**, o PBOC deixou o CNY cair 1,9% num só dia, depois de meses colado em 6,20. O mercado reagiu forte. O Fed **não subiu** juros em setembro e citou "condições internacionais".
- A alta de EMFX causada pelo Fed dovish **não pôde ser operada**: EMFX só fez fundo no início de 2016, quando o USD-CNY atingiu o pico. Uma China instável pesa mais que um Fed dovish.
- As reservas caíram de ~US$ 3,6 tri (jul/2015) para ~US$ 3,0 tri (início de 2017). Ainda não está claro se o CNY se estabilizou pela intervenção ou pela virada do DXY.

## Sensibilidade das moedas ao CNH (controlando pelo EUR)
- Mais expostas (beta 0,5–0,9): ZAR, CLP, AUD, COP, NZD, KRW.
- Intermediárias (~0,5): JPY, CAD, RUB, TWD, SGD, NOK.
- **MXN** é quase tão "seguro" quanto o CHF diante de medos com a China. Prefira MXN em escaladas da guerra comercial EUA–China.
- O JPY deixou de ser o principal fator para USD-Ásia. Hoje o fator é o CNH.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [FX direcional (EM contra USD)](../../trades/fx-direcional.md), [Opções de FX](../../trades/opcoes-fx.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 3.6.
