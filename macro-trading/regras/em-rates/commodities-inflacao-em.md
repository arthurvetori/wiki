---
type: Trading Rule
title: "Commodities e inflação EM: receba juros nos produtores"
description: "A inflação é global (o 1º componente explica 55-83%); nos produtores de commodities, commodities mais caras derrubam a inflação via câmbio. Commodities passam para o PPI, depois o CPI, depois o núcleo, depois a decisão do BC."
tags: [commodities, inflacao, pass-through, ppi, colombia]
x-wiki-asset-class: [em-rates]
x-wiki-trade-types: [receiver, rates-valor-relativo]
x-wiki-book-section: "6.12, 6.14"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 6.12, 6.14"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Commodities e inflação EM

> **Regra:**
> 1. Quando o mundo teme inflação por **commodities em alta**, **receba juros nos produtores de commodities** (Brasil, Chile, Colômbia, Peru, Rússia, África do Sul, Indonésia, Malásia). A moeda deles se valoriza e derruba a inflação de bens comercializáveis.
> 2. Quando as commodities **já viraram para baixo** (também em moeda local), os melhores receivers estão nos países **não produtores** que ainda têm inflação acima da meta, seja por defasagem ou por pressão doméstica.

## Cadeia de transmissão
Commodities → **PPI** → **CPI cheio** → **núcleo** → **decisão do BC**. Os BCs EM costumam ter meta para o CPI **cheio**, não para o núcleo.

## Evidência
- Análise de componentes principais da inflação global: o 1º componente (global, ligado às commodities) explica **83%** da inflação na Ásia emergente, **61%** em CEEMEA e **55%** na Latam.
- As cargas são **negativas** justamente para os exportadores de commodities.

## Exemplo do livro
- **Colômbia:** a inflação **disparou com o petróleo em queda** (o peso desvalorizou), o contrário do que acontece num importador. O mesmo valeu para Brasil, Chile e Peru.

## Técnica simples: efeitos de base
- Ajuste sazonal em EM é pouco confiável. Veja **quando a inflação anual disparou ou despencou**: a dinâmica muda quando esses meses saem da janela de 12 meses.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Receiver (receber juros)](../../trades/receiver.md), [Valor relativo em juros (cross-country)](../../trades/rates-valor-relativo.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seções 6.12 e 6.14.
