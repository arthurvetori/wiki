---
type: Trade Type
title: "Butterfly de curva (barbell contra bullet)"
description: "Compra as asas (barbell) e vende o miolo (bullet), ou o contrário, em geral cash-neutral e $duration-neutral. Ganha com convexidade em choques paralelos e com movimentos específicos de inclinação e curvatura."
tags: [butterfly, barbell, bullet, curvatura, convexidade, valor-relativo]
x-wiki-asset-class: [renda-fixa]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Butterfly de curva (barbell contra bullet)

**Montagem (cap. 8.1.3):** compra as asas (curto e longo) e vende o miolo, com pesos tais que a operação seja **cash-neutral** e **$duration-neutral**. No exemplo do livro: vende 1.000 títulos de 5 anos e compra 579 de 2 anos e 421 de 10 anos.[^martellini2003]

**Perfil:**
- Com choques **paralelos**, a butterfly tem **convexidade positiva**: ganha com choques grandes para qualquer lado.
- Com movimentos de **inclinação e curvatura**, o resultado pode mudar muito. Os autores mostram que há vários "tipos" de butterfly (nem todos cash-neutral), cada um montado para ganhar com um movimento específico. Medem o risco com as $durations de nível, inclinação e curvatura de Nelson-Siegel.

**Versão de mesa (em swaps):** veja a [butterfly de macro-trading](../../macro-trading/trades/butterfly.md) (pesos 50/50, por regressão ou PCA). A regra [Escolha a butterfly pelo cenário de curva](../regras/gestao-ativa/escolha-a-butterfly-pelo-cenario.md) resume a escolha.

## Regras que usam este trade

<!-- regras:auto -->
* [Duration só serve para choques pequenos e paralelos](../regras/risco/duration-so-para-choques-pequenos-e-paralelos.md) - O hedge por duration supõe deslocamentos pequenos e paralelos da curva. Para choques grandes, acrescente a convexidade; para mudanças de forma, hedgeie por fatores (PCA ou Nelson-Siegel).
* [Escolha a butterfly (ou o barbell) pelo cenário de curva, não só pela convexidade](../regras/gestao-ativa/escolha-a-butterfly-pelo-cenario.md) - Butterflies cash e $duration-neutras ganham com choques paralelos grandes (convexidade), mas o resultado é dominado pelos movimentos de inclinação e curvatura. Monte o tipo de butterfly que ganha no cenário que você espera.
<!-- /regras:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003).
