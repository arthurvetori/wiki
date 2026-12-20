---
type: Trading Rule
title: "Neutralize mercado e setor antes de operar reversão"
description: "A reversão à média funciona no resíduo, não no preço bruto. Tire o mercado e os fatores setoriais de cada ação antes de calcular o sinal, e hedgeie com eles na carteira."
tags: [stat-arb, residuos, neutralizacao, pca]
x-wiki-asset-class: [quant-acoes]
x-wiki-trade-types: [stat-arb-residual, reversao-curto-prazo, pares]
sources:
  - id: arbest
    resource: ../../fontes/arbitragem-estatistica-e-microestrutura.md
    title: "Referências de arbitragem estatística e microestrutura"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Neutralize mercado e setor antes de operar reversão

> **Regra:**
> 1. Calcule o sinal de reversão sobre o **resíduo** de cada ação contra mercado e setor (ETF ou componentes principais).
> 2. Mantenha a carteira neutra a esses fatores.
> 3. Opere só resíduos com reversão rápida (meia-vida curta).

## Por que funciona
Movimentos de setor e de mercado têm momentum e não revertem no curto prazo; o componente específico de cada ação, sim. Sem neutralizar, a estratégia aposta sem querer contra tendências setoriais.

## Evidência
Avellaneda e Lee (2010) modelam o resíduo contra PCA ou ETFs setoriais como Ornstein-Uhlenbeck; com ETFs obtêm Sharpe de 1,1 em 1997–2007 e com PCA 0,9 em 2003–2007, com piora depois de 2002.[^al2010]

## Ressalvas
Os fatores estimados mudam com o tempo; com muitos componentes, parte do sinal é removida junto com o ruído. O desempenho caiu ao longo da amostra.

[^al2010]: Avellaneda e Lee (2010), *Quantitative Finance* 10(7).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Arbitragem estatística por resíduos (PCA ou ETFs)](../../trades/stat-arb-residual.md), [Reversão de curto prazo](../../trades/reversao-curto-prazo.md), [Pairs trading](../../trades/pares.md)
<!-- /trades:auto -->
