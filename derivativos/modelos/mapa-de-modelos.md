---
type: Concept
title: "Mapa de modelos de derivativos (onde está cada um na wiki)"
description: "Um índice dos modelos do Hull e onde a wiki os detalha: equity e FX (seção de opções), juros (renda fixa e esta seção), crédito, exóticos e smile."
tags: [modelos, mapa, black-scholes, binomial, juros, credito, smile]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Mapa de modelos de derivativos (onde está cada um na wiki)

| Família (cap. do Hull) | Modelos | Onde está na wiki |
|---|---|---|
| Equity, índices, FX (13, 15, 17) | binomial, Black-Scholes-Merton, Garman-Kohlhagen | [Black-Scholes](../../opcoes/modelos/black-scholes.md), [binomial](../../opcoes/modelos/binomial.md) |
| Futuros (18) | Black (1976) | [Black-Scholes](../../opcoes/modelos/black-scholes.md), [Black-76 em juros](../../renda-fixa/modelos/black-76-caps-swaptions.md) |
| Smile (20, 27) | CEV, saltos (Merton), variance-gamma, vol estocástica, função de vol implícita (vol local) | [comparativo de modelos de opções](../../opcoes/modelos/comparativo-de-modelos.md) |
| Numéricos (21, 27) | árvores, Monte Carlo, diferenças finitas; trees para caminho e barreiras; Longstaff-Schwartz | [Métodos numéricos (Hull)](metodos-numericos-hull.md) |
| Juros de mercado (29, 33) | Black para bond options, caps e swaptions; HJM; LMM (BGM) | [Modelos de juros de mercado](modelos-de-juros-de-mercado.md) |
| Taxa curta (31–32) | Vasicek, CIR; Ho-Lee, Hull-White, BDT, Black-Karasinski | [comparativo de modelos de juros](../../renda-fixa/modelos/comparativo-de-modelos-de-juros.md) |
| Crédito (24–25) | Merton, intensidade, cópula gaussiana | [modelos de crédito](../../renda-fixa/modelos/modelos-de-credito.md), [risco de crédito](../conceitos/risco-de-credito.md) |
| XVA (9, 24) | Monte Carlo de exposição, CVA, FVA, MVA, KVA | [Visão geral de XVA](../xva/visao-geral-xva.md) |

**Observação de Hull sobre smile (cap. 27):** o CEV gera um smile parecido com o de ações; os saltos, um parecido com o de moedas; a vol estocástica e o variance-gamma servem para os dois; a função de vol implícita fita qualquer padrão de europeias.[^hull2022]

[^hull2022]: Hull (2022), caps. 20, 21 e 27.
