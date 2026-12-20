---
type: Trading Rule
title: "Use probabilidades neutras ao risco no preço (CVA) e reais nos cenários (PFE, credit VaR)"
description: "As probabilidades de default implícitas nos spreads são bem maiores que as históricas. Para apreçar CVA e CDS, use as neutras ao risco; para limites, PFE e credit VaR, as reais."
tags: [cva, probabilidade-de-default, neutra-ao-risco, credit-var, pfe]
x-wiki-asset-class: [derivativos-geral]
x-wiki-trade-types: [cds, hedge-de-cva, tranche-de-cdo, total-return-swap]
x-wiki-book-section: "24.5, 24.7, 24.9"
sources:
  - id: hull2022
    resource: ../../fontes/hull-2022-options-futures-derivatives.md
    title: "Hull (2022), seção 24.5, 24.7, 24.9"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Use probabilidades neutras ao risco no preço (CVA) e reais nos cenários (PFE, credit VaR)

> **Regra:**
> - **Preço** (CVA, DVA, CDS, tranches de CDO, TRS): probabilidades **neutras ao risco**, tiradas dos spreads (`λ ≈ s/(1−R)`), e exposições simuladas na medida neutra ao risco.
> - **Gestão de risco** (PFE, limites, credit VaR, cenários): probabilidades **reais** (históricas) e dinâmica de mercado real.

## Por que funciona
Estamos valorando fluxos futuros, o que implica avaliação neutra ao risco. As probabilidades dos spreads embutem prêmio de risco e de liquidez e ficam **várias vezes** acima das históricas: em 2008, a fuga para a qualidade aumentou muito essa distância.[^hull2022]

## Ressalvas
- Hull observa que a PFE é uma medida de cenário e deveria usar estimativas reais. Isso costuma ser ignorado.
- Para contrapartes sem CDS líquido, os spreads vêm de proxies (rating, setor, região), com erro relevante.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Credit default swap (CDS)](../../trades/cds.md), [Hedge de CVA](../../trades/hedge-de-cva.md), [Tranches de CDO (sintético)](../../trades/tranche-de-cdo.md), [Total return swap (TRS)](../../trades/total-return-swap.md)
<!-- /trades:auto -->

[^hull2022]: Hull (2022), seção 24.5, 24.7, 24.9.
