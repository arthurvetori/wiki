---
type: Trading Rule
title: "65% global, 35% local: direção vem da macro global"
description: "A macro global explica cerca de 2/3 dos retornos de EMFX, crédito e ações EM; juros locais são a exceção (36%)."
tags: [top-down, macro-global, valor-relativo]
x-wiki-asset-class: [emfx, em-rates, em-credit]
x-wiki-trade-types: [fx-valor-relativo]
x-wiki-book-section: "2.1"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 2.1"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# 65% global, 35% local

> **Regra:** use a **macro global** para decidir a **direção** das posições em EM. Use os **fundamentos locais** só para **valor relativo**. A exceção são os juros locais, onde o fator local (o banco central) domina.

## Evidência
Regressão dos retornos de EM contra DXY, UST 10 anos, US HY, S&P 500 e o índice de commodities da Bloomberg (2002–2018):

| Classe | R² médio |
|---|---|
| EMFX | 66% |
| Ações EM | 63% |
| Spreads EMBI | 62% |
| **Juros EM** | **36%** |

- Em geral, o ativo DM "equivalente" é o principal fator: DXY para EMFX, S&P para ações e US HY/S&P para EMBI.
- Num exercício com previsão perfeita de cada fator, **US HY** foi o fator macro mais importante entre as classes. EUR-USD foi o mais importante para EMFX.

## Como operar
- Uma história local (eleição, escândalo) deve ser operada em **valor relativo**: compre ou venda a moeda contra **outra moeda EM de volatilidade parecida**, e não contra o USD.

## Exemplo do livro
- **BRL na crise de Dilma Rousseff/Lava Jato:** mesmo sendo uma história bem idiossincrática, o gráfico de USD-BRL foi quase igual ao do índice EMFX. Não houve uma semana sequer em que o BRL caísse muito enquanto EMFX ia bem. O BRL seguiu refém do dólar global.

## Ressalvas
- As correlações macro podem mudar de regime. Até 2013, juros americanos mais altos coincidiam com EMFX mais forte. Depois do taper de 2013, passaram a ser negativos para EMFX.
- Quando EM se descola do fator global, isso costuma ser uma **oportunidade**, porque depois a relação volta.

## Veja também
- [Spreads de US HY são piores que alta do VIX](us-hy-pior-que-vix.md)
- [Trade de valor relativo em FX](../../trades/fx-valor-relativo.md)

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [FX valor relativo (cross EM/EM)](../../trades/fx-valor-relativo.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 2.1.
