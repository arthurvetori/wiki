---
type: Trade Type
title: "Indexação de carteira de bonds"
description: "Replicar um índice de renda fixa sem comprar todos os títulos: por células, por tracking error mínimo, por fatores ou com futuros e swaps."
tags: [indexacao, gestao-passiva, tracking-error, fatores]
x-wiki-asset-class: [renda-fixa]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Indexação de carteira de bonds

**Métodos (cap. 7):** amostragem estratificada, minimização de tracking error, réplica por fatores e derivativos (futuros e swaps). Veja os trade-offs em [gestão passiva](../conceitos/gestao-passiva.md).[^martellini2003]

**Quando usar:** gestores passivos e também gestores ativos sem visão definida, que "voltam ao índice".

**Ponto-chave:** a qualidade da réplica depende da **matriz de covariância** dos retornos (tracking error) ou do **modelo de fatores**. As duas exigem estimação cuidadosa.

## Regras que usam este trade

<!-- regras:auto -->
* [Duration só serve para choques pequenos e paralelos](../regras/risco/duration-so-para-choques-pequenos-e-paralelos.md) - O hedge por duration supõe deslocamentos pequenos e paralelos da curva. Para choques grandes, acrescente a convexidade; para mudanças de forma, hedgeie por fatores (PCA ou Nelson-Siegel).
* [Faça timing entre Treasury, corporate e high yield de forma neutra ao mercado](../regras/gestao-ativa/timing-de-estilo-market-neutral.md) - Os retornos das classes de renda fixa são em parte previsíveis por variáveis econômicas. Uma estratégia que alterna entre Treasury, IG e HY mantendo exposição zero ao índice global isola o ganho do timing.
<!-- /regras:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003).
