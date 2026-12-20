---
type: Trade Type
title: "Barbell, bullet e ladder"
description: "Bullet concentra num prazo; barbell divide entre curto e longo; ladder espalha igualmente. Com a mesma duration, o barbell tem mais convexidade e ganha em choques paralelos grandes, mas perde em certos movimentos de inclinação e curvatura."
tags: [barbell, bullet, ladder, convexidade, curvatura]
x-wiki-asset-class: [renda-fixa]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Barbell, bullet e ladder

**Estruturas (cap. 8.1.3):**
- **Bullet:** tudo num prazo (por exemplo, 100% em 5 anos).
- **Barbell:** metade curta, metade longa (por exemplo, 6 meses e 30 anos).
- **Ladder:** valores iguais em vários prazos.

**Convexidade:** a convexidade de um zero-cupom cresce mais que linearmente com o prazo. Então a combinação de dois prazos extremos (barbell) tem **mais convexidade** que o bullet de mesma duration. Em choques **paralelos** grandes, o barbell ganha.[^martellini2003]

**Mas:** o barbell costuma ter **yield menor** (paga pela convexidade) e perde se a curva achatar no miolo ou se a corcova mudar. O resultado depende dos movimentos de **inclinação e curvatura**, não só do nível. Veja [butterfly de curva](butterfly-de-curva.md) e [Escolha a butterfly pelo cenário de curva](../regras/gestao-ativa/escolha-a-butterfly-pelo-cenario.md).

## Regras que usam este trade

<!-- regras:auto -->
* [Duration só serve para choques pequenos e paralelos](../regras/risco/duration-so-para-choques-pequenos-e-paralelos.md) - O hedge por duration supõe deslocamentos pequenos e paralelos da curva. Para choques grandes, acrescente a convexidade; para mudanças de forma, hedgeie por fatores (PCA ou Nelson-Siegel).
* [Escolha a butterfly (ou o barbell) pelo cenário de curva, não só pela convexidade](../regras/gestao-ativa/escolha-a-butterfly-pelo-cenario.md) - Butterflies cash e $duration-neutras ganham com choques paralelos grandes (convexidade), mas o resultado é dominado pelos movimentos de inclinação e curvatura. Monte o tipo de butterfly que ganha no cenário que você espera.
<!-- /regras:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003).
