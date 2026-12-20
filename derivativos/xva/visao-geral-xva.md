---
type: Concept
title: "Visão geral dos XVAs: CVA, DVA, FVA, MVA e KVA"
description: "Os XVAs ajustam o valor 'sem default' de um portfólio de derivativos por risco de contraparte (CVA), risco próprio (DVA), custo de financiamento (FVA), margem inicial (MVA) e capital (KVA). Os dois primeiros são consenso; os três últimos, polêmicos."
tags: [xva, cva, dva, fva, mva, kva, contraparte]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
  - id: xva-refs
    resource: ../fontes/referencias-xva-e-regulacao.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Visão geral dos XVAs: CVA, DVA, FVA, MVA e KVA

**Ponto de partida:** os modelos (Black-Scholes, árvores, Monte Carlo) dão o **valor sem default** `f_nd`, supondo que nenhum lado quebra e que tudo se financia à taxa livre de risco. Os XVAs corrigem isso:[^hull2022]

`Valor = f_nd − CVA + DVA − FVA − MVA − KVA`

| Ajuste | O que mede | Sinal | Status teórico (Hull) | Página |
|---|---|---|---|---|
| **CVA** | VP da perda esperada se a **contraparte** quebrar | reduz o valor | consenso | [CVA](cva.md) |
| **DVA** | VP do "ganho" se o **próprio banco** quebrar | aumenta o valor | consenso, mas desconfortável | [DVA](dva.md) |
| **FVA** = FCA − FBA | custo (ou benefício) de financiar posições **não colateralizadas** | em geral reduz | **polêmico** | [FVA](fva.md) |
| **MVA** | custo de financiar a **margem inicial** | reduz | **polêmico** | [MVA](mva.md) |
| **KVA** | custo do **capital regulatório** incremental | reduz | **polêmico** | [KVA](kva.md) |

## A grande divergência
Segundo Hull, os economistas financeiros não têm problema com CVA e DVA, mas têm reservas sobre FVA, MVA e KVA. O motivo: pela teoria (Modigliani-Miller e Hull-White), o **jeito de financiar** um investimento não deveria mudar o seu valor. O que importa é o **risco** do investimento. Muitos bancos, porém, usam o **custo médio** de captação e de capital, e não o **marginal**. Veja [Use custo marginal, não médio](../regras/xva/fva-mva-custo-marginal-nao-medio.md).

## Nível de cálculo
| XVA | Calcula por | Por quê |
|---|---|---|
| CVA, DVA | **portfólio com a contraparte** (netting set) | o netting muda a exposição |
| FVA | **operação** (aproximadamente) | o financiamento líquido é a soma das operações |
| MVA | portfólio na **CCP** ou no netting set de margem | a margem inicial é calculada sobre o portfólio |
| KVA | às vezes o **banco inteiro** | as regras de capital são de carteira |

## Cálculo
Todos exigem **Monte Carlo** de exposições, financiamento e capital futuros. Os bancos guardam as trajetórias simuladas para calcular rápido o efeito **incremental** de uma nova operação. Alguns usam **redes neurais** treinadas nas simulações para responder em tempo real. A CVA é gerida como um derivativo: gregas, cenários e hedge com CDS. Veja [Hedge de CVA](../trades/hedge-de-cva.md).

## Implementação
[`derivativos.py`](../codigo/derivativos.py) tem perfis de exposição por Monte Carlo, CVA (com os exemplos do livro), colateral com período de margem de risco, FVA, MVA, KVA e o valor total ajustado (`xva_total`).

[^hull2022]: Hull (2022), cap. 9.
