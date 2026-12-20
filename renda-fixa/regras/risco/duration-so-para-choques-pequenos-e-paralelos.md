---
type: Trading Rule
title: "Duration só serve para choques pequenos e paralelos"
description: "O hedge por duration supõe deslocamentos pequenos e paralelos da curva. Para choques grandes, acrescente a convexidade; para mudanças de forma, hedgeie por fatores (PCA ou Nelson-Siegel)."
tags: [duration, convexidade, hedge, fatores, pca]
x-wiki-asset-class: [renda-fixa]
x-wiki-trade-types: [barbell-e-bullet, butterfly-de-curva, indexacao]
x-wiki-book-section: "5-6"
sources:
  - id: martellini2003
    resource: ../../fontes/martellini-2003-fixed-income-securities.md
    title: "Martellini, Priaulet & Priaulet (2003), seção 5-6"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Duration só serve para choques pequenos e paralelos

> **Regra:**
> 1. **Choque pequeno e paralelo:** basta o hedge por $duration.
> 2. **Choque grande:** zere também a **convexidade** (dois instrumentos de hedge).
> 3. **Mudança de forma:** identifique 2 ou 3 fatores (nível, inclinação, curvatura) e zere a exposição a cada um, com tantos instrumentos quantos fatores.

## Por que funciona
- A curva **não** se move só em paralelo: três fatores explicam mais de 95% das variações, e o nível sozinho não basta.[^martellini2003]
- A relação preço-yield é convexa. Para choques grandes, a aproximação linear erra. Os testes da wiki mostram mais de 5× menos erro com a convexidade num choque de 200 bp.

## Ressalvas
- Mais fatores pedem mais instrumentos e mais rebalanceamento (custos).
- Os loadings de PCA mudam com a janela. As durations de Nelson-Siegel dependem do modelo. Veja [hedge por fatores](../../conceitos/hedge-por-fatores.md).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Barbell, bullet e ladder](../../trades/barbell-e-bullet.md), [Butterfly de curva (barbell contra bullet)](../../trades/butterfly-de-curva.md), [Indexação de carteira de bonds](../../trades/indexacao.md)
<!-- /trades:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), seção 5-6.
