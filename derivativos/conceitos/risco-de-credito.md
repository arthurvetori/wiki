---
type: Concept
title: "Risco de crédito: probabilidades de default, recuperação e credit VaR"
description: "Probabilidades de default vêm de dados históricos (reais), de spreads de títulos (neutras ao risco, bem maiores) ou de ações (Merton). Use as neutras ao risco para apreçar e as reais para cenários e credit VaR."
tags: [credito, default, hazard-rate, recuperacao, merton, credit-var, copula]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Risco de crédito: probabilidades de default, recuperação e credit VaR

## Três fontes de probabilidade de default (cap. 24)
| Fonte | Tipo | Uso |
|---|---|---|
| **Histórico** (matrizes das agências) | **mundo real** | cenários, credit VaR, capital |
| **Spreads de títulos ou CDS**: `λ ≈ s/(1−R)` | **neutra ao risco** | **apreçamento** (CVA, CDS) |
| **Ações (Merton):** ação = call sobre os ativos | real ou neutra ao risco | sinais de crédito (EDF da Moody's KMV) |

**A diferença é grande.** Na tabela do livro, a hazard rate implícita nos títulos é várias vezes maior que a histórica. A razão cai com a piora do rating, mas a diferença absoluta cresce. Exemplo com dados recentes: um Baa tem hazard histórica de ~0,34% ao ano em 7 anos, contra ~3% implícitos num spread de ~1,8%. A diferença é o prêmio de risco de crédito e de liquidez, e explodiu na fuga para a qualidade de 2008.[^hull2022]

Veja também [spread de crédito](../../renda-fixa/conceitos/spread-de-credito.md) e [modelos de crédito](../../renda-fixa/modelos/modelos-de-credito.md) em renda fixa.

## Recuperação
A recuperação é a fração do valor de face recebida após o default, medida pelo preço do título logo depois. É **negativamente correlacionada** com as taxas de default: em anos ruins, recupera-se menos.

## Correlação de default e credit VaR (24.8–24.9)
- **Cópula gaussiana de tempo até o default:** um fator comum gera a correlação. É a base do capital regulatório de crédito (Basileia IRB) e do apreçamento de [tranches de CDO](../trades/tranche-de-cdo.md).
- **CreditMetrics:** simula **migrações** de rating com cópula gaussiana.
- O credit VaR usa probabilidades **reais**.

## Risco de crédito em derivativos
Leva ao [CVA e ao DVA](../xva/visao-geral-xva.md). A seção 24.7 do livro é a base das páginas de [exposição](../xva/exposicao-e-netting.md) e de [CVA](../xva/cva.md).

[^hull2022]: Hull (2022), cap. 24.
