---
type: Trade Type
title: "Caps, floors e collars"
description: "Cap protege um devedor flutuante contra alta de juros; floor protege um investidor contra queda; collar combina os dois para reduzir o custo."
tags: [cap, floor, collar, opcoes-de-juros, hedge]
x-wiki-asset-class: [renda-fixa]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Caps, floors e collars

**Instrumentos (cap. 15.2):**
- **Cap:** soma de caplets. Cada um paga `max(taxa − K, 0)` sobre o nocional e o período.
- **Floor:** soma de floorlets, `max(K − taxa, 0)`.
- **Collar:** cap comprado + floor vendido (custo baixo ou zero, com a taxa travada numa faixa).[^martellini2003]

**Apreçamento:** [Black-76](../modelos/black-76-caps-swaptions.md), caplet a caplet. A cotação é em vol (flat ou por caplet). Paridade: cap − floor = swap.

**Usos:** tomadores de dívida flutuante (cap), investidores em flutuante (floor) e quem quer limitar o custo do hedge (collar). Veja também [Collar e seagull](../../opcoes/trades/collar.md) em opções.

## Regras que usam este trade

<!-- regras:auto -->
* [Use Black-76 para cotar vanillas e um modelo de curva calibrado para exóticos](../regras/derivativos-de-juros/black-76-para-cotar-modelo-de-curva-para-exoticos.md) - Black-76 é o padrão de cotação de caps, floors e swaptions, mas trata cada forward isoladamente. Para Bermudas, callables e produtos que dependem da forma da curva, use um modelo de arbitragem calibrado às vanillas.
<!-- /regras:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003).
