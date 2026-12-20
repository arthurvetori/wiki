---
type: Trading Rule
title: "No FVA e no MVA, use o custo de financiamento marginal, não o custo médio do banco"
description: "Margem e posições hedgeadas são investimentos de baixíssimo risco: o retorno exigido sobre elas fica perto da taxa livre de risco. Cobrar o custo médio de captação superestima FVA e MVA e empurra o banco para o risco."
tags: [fva, mva, financiamento, custo-marginal, hull-white]
x-wiki-asset-class: [derivativos-geral]
x-wiki-trade-types: [compensacao-central, colateralizacao-csa]
x-wiki-book-section: "9.2"
sources:
  - id: hull2022
    resource: ../../fontes/hull-2022-options-futures-derivatives.md
    title: "Hull (2022), seção 9.2"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# No FVA e no MVA, use o custo de financiamento marginal, não o custo médio do banco

> **Regra:** no FVA e no MVA, use como spread de financiamento o custo **marginal** de financiar um ativo de baixo risco (perto da taxa livre de risco mais um componente de **liquidez**), não o custo médio de captação do banco.

## Evidência e argumentos (Hull, cap. 9.2)
- **Números do livro:** margem remunerada a fed funds − 20 bp e captação média a fed funds + 100 bp dão **120 bp** de custo pelo método médio, mas só **30 bp** se o retorno exigido sobre a margem for fed funds + 10 bp.[^hull2022]
- **DVA2:** o spread de crédito da dívida tem a contrapartida do benefício de poder não pagá-la; não precisa ser repassado à mesa.
- **Projeto sem risco:** com taxa livre de risco de 2% e captação a 3,5%, um projeto sem risco que rende 3% **deve** ser feito. Projetos sem risco **baixam** o custo médio do banco.
- **Andersen-Duffie-Song:** investir em margem transfere riqueza dos acionistas para os credores.
- **Analogia com o WACC:** usar uma única taxa para todos os projetos favorece os arriscados e torna a empresa mais arriscada com o tempo.

## Ressalvas
- A parte do spread que é de **liquidez** (e não de default) é um custo real: pode entrar no FVA.
- Na prática, muitos bancos usam o custo médio, e o preço de mercado reflete isso. Quem usa o custo marginal pode "ganhar" negócios que os outros recusam.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Compensação central (CCP) contra bilateral](../../trades/compensacao-central.md), [Colateralização via CSA](../../trades/colateralizacao-csa.md)
<!-- /trades:auto -->

[^hull2022]: Hull (2022), seção 9.2.
