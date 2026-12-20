---
type: Source
title: "Options, Futures, and Other Derivatives, 11ª ed. global (Hull, 2022)"
description: "O livro-texto de referência em derivativos: futuros, swaps, opções, gregas, smile, métodos numéricos, VaR, crédito, XVAs, exóticos e modelos de juros."
resource: urn:isbn:9781292410654
tags: [livro, derivativos, futuros, swaps, opcoes, xva, credito, var]
author: [John C. Hull]
publisher: Pearson
year: 2022
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Options, Futures, and Other Derivatives (Hull, 11ª ed. global, 2022)

**Ideia central:** um arcabouço único para **todos** os derivativos, baseado em ausência de arbitragem e avaliação neutra ao risco. A 11ª edição foi reescrita para o mundo **pós-Libor** (SOFR e outras taxas overnight) e traz um capítulo próprio sobre **XVAs**.

> A wiki resume e reescreve as ideias do livro com outras palavras, para estudo. Ela não substitui o livro. Na pasta `pdf/` também há a 9ª edição. Os números de capítulo aqui são os da 11ª.

## Capítulos e onde aparecem na wiki

| Cap. | Tema | Páginas |
|---|---|---|
| 1–2 | Mercados, futuros, CCPs e margens | [Forwards e futuros](../conceitos/forwards-e-futuros.md), [compensação central](../trades/compensacao-central.md) |
| 3 | Hedge com futuros | [Hedge com futuros](../conceitos/hedge-com-futuros.md), [regras de hedge](../regras/hedge/index.md) |
| 4, 6 | Taxas de juros, OIS/SOFR, futuros de juros | [Taxas, OIS e SOFR](../conceitos/taxas-ois-e-sofr.md); veja também [renda fixa](../../renda-fixa/index.md) |
| 5 | Preços forward e futuro | [Forwards e futuros](../conceitos/forwards-e-futuros.md) |
| 7, 34 | Swaps | [Swaps e swaps de moeda](../conceitos/swaps-e-swaps-de-moeda.md) |
| 8 | Securitização e a crise de 2007 | [Securitização e crise](../conceitos/securitizacao-e-crise-de-2007.md) |
| **9** | **XVAs (CVA, DVA, FVA, MVA, KVA)** | [Visão geral de XVA](../xva/visao-geral-xva.md) e páginas em [xva/](../xva/index.md) |
| 10–12 | Opções: mecânica, propriedades, estratégias | [Propriedades das opções](../conceitos/propriedades-das-opcoes.md); estratégias em [opções](../../opcoes/trades/index.md) |
| 13–15, 28 | Binomial, processos, Black-Scholes-Merton, martingales | [Avaliação neutra ao risco](../conceitos/avaliacao-neutra-ao-risco.md), [processos e Itô](../conceitos/processos-estocasticos-e-ito.md) |
| 17–20 | Índices e moedas, Black-76, gregas, smile | ver a seção [opções](../../opcoes/index.md) |
| 21, 27 | Métodos numéricos | [Métodos numéricos (Hull)](../modelos/metodos-numericos-hull.md) |
| 22–23 | VaR, ES, vol e correlação | [VaR e expected shortfall](../conceitos/var-e-expected-shortfall.md) |
| 24 | Risco de crédito, CVA em detalhe | [Risco de crédito](../conceitos/risco-de-credito.md), [CVA](../xva/cva.md) |
| 25 | Derivativos de crédito | [CDS](../trades/cds.md), [CDO](../trades/tranche-de-cdo.md), [TRS](../trades/total-return-swap.md) |
| 26 | Exóticos | [Barreiras](../../opcoes/trades/barreiras-e-touch.md) e o [mapa de modelos](../modelos/mapa-de-modelos.md) |
| 29–33 | Modelos de juros | [Modelos de juros de mercado](../modelos/modelos-de-juros-de-mercado.md) |
| 30 | Convexidade, timing, quanto | [Ajustes de convexidade](../conceitos/ajustes-de-convexidade-timing-quanto.md) |
| 35–36 | Commodities, clima, opções reais | [Commodities, clima e opções reais](../conceitos/commodities-clima-e-opcoes-reais.md) |
| 37 | Desastres com derivativos | [regras de lições](../regras/licoes/index.md) |

**Implementações:** [`derivativos.py`](../codigo/derivativos.py), com testes em [`test_derivativos.py`](../codigo/test_derivativos.py). Os testes reproduzem os exemplos numéricos do livro.
