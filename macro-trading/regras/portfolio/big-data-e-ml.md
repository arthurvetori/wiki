---
type: Trading Rule
title: "Big data e machine learning em EM: foque no CPI e na China"
description: "Big data é uma corrida armamentista em que só quem chega primeiro ganha. Em renda fixa EM, use para prever o CPI oficial (web scraping) e a atividade real chinesa (satélites); use ML supervisionado com interpretação humana."
tags: [big-data, machine-learning, cpi, web-scraping, satelite, random-forest]
x-wiki-asset-class: [em-rates, emfx]
x-wiki-trade-types: [fx-direcional]
x-wiki-book-section: "11.1-11.2"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 11.1-11.2"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Big data e machine learning em EM

> **Regra:**
> - **Big data:** o alfa é de quem **chega primeiro** e depois some ("vender pás em vez de cavar ouro"). Em renda fixa EM, invista em: (1) **prever o CPI oficial** (web scraping de preços; é preciso conhecer o método do instituto de estatística, e a Citi teve sucesso no México) e (2) **atividade real da China** (rastrear navios de carga por satélite, já que o PIB oficial é suavizado).
> - **ML:** prefira técnicas **interpretáveis**. Só incorpore as variáveis que fazem **sentido fundamental** ("humano + computador de xadrez ganha do computador sozinho"). Séries temporais diárias raramente são "big data" e há risco alto de overfitting.

## Exemplo do livro: corrida de modelos de IA no BRL semanal
- Entradas: índices de surpresa econômica (EM, BRL, EUR) e médias móveis de 4, 10 e 20 semanas. Classificadores: random forest, regressão logística, SVM, gradient boosting, KNN e um classificador de votação.
- **Random forest e gradient boosting** tiveram IR acima da média simples dos sinais. O **classificador de votação** superou a média simples dos sinais de ML.
- Uso sugerido: combinar sinais fundamentais e técnicos com classificadores.

## EM não vai acabar
- Com mais riqueza, o peso dos serviços cresce, o repasse cambial cai e os juros se descolam do FX (o teste do VIX tende a mudar). Mas **não é um caminho de mão única**: a **Grécia** passou de quase sem risco a uma correlação positiva com o VIX. O **Chile** (protestos de 2019) pode perder o status de "Suíça da Latam". Recessões globais empurram a pedra de Sísifo morro abaixo.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [FX direcional (EM contra USD)](../../trades/fx-direcional.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), cap. 11.
