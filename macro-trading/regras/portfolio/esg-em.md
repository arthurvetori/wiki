---
type: Trading Rule
title: "ESG em EM: ajuste pelo estágio de desenvolvimento e olhe a mudança"
description: "Notas ESG agregadas punem os países pobres; use fundos de um fator só (priorizando externalidades como CO2), ajuste pelo PIB per capita e premie a melhora, não o nível."
tags: [esg, co2, externalidade, pib-per-capita]
x-wiki-asset-class: [em-credit, em-local]
x-wiki-trade-types: [alocacao]
x-wiki-book-section: "10.5"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 10.5"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# ESG em EM: não é justo (do jeito atual)

> **Regra (proposta dos autores):**
> - Em vez de uma nota agregada, use **fundos ESG de um fator só**. Assim fica claro quanto cada fator custa em desempenho, e o volume em cada fundo define os pesos.
> - Dê mais peso a critérios com **externalidade** (por exemplo, **CO2**, cujo custo cai sobre outros países).
> - **Ajuste pelo estágio de desenvolvimento** (regressão contra o PIB per capita e o seu quadrado) e **premie a melhora** (variação do resíduo), não o nível.

## Evidência
- CO2 por dólar de PIB: o rank mediano de DM é 51 e o de EM, 36 (rank 1 = mais emissor; os 13 piores são EM). **Ajustado pelo PIB per capita**, o DM mediano cai para **19**, pior que o EM mediano. **Os EUA entram no top 10 dos piores, à frente da China.**
- Na **melhora**, o rank mediano de DM é 35 e o de EM, 42. Ucrânia, África do Sul e China estão entre os que mais melhoraram.
- O índice ESG do EMBI teve desempenho igual ao do EMBI comum. Os dados chegam com atraso (CO2 anual, com 1 ano de defasagem). NLP de jornais pode deixar as notas mais atuais.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Construção de carteira e alocação](../../trades/alocacao.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 10.5.
