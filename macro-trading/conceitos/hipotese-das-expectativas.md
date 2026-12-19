---
type: Concept
title: "Hipótese das expectativas (e por que ela falha)"
description: "A teoria de que o juro longo é só a média dos juros curtos esperados. Os dados a rejeitam: curva inclinada antecipa retorno extra na ponta longa, não só alta dos juros curtos."
tags: [curva, hipotese-das-expectativas, term-premium, forwards]
sources:
  - id: campbell1991
    resource: ../fontes/campbell-shiller-1991-yield-spreads.md
  - id: cochrane2005
    resource: ../fontes/cochrane-piazzesi-2005-bond-risk-premia.md
  - id: koijen2018
    resource: ../fontes/koijen-et-al-2018-carry.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Hipótese das expectativas

**Definição:** o yield de um título longo seria igual à média dos juros curtos esperados até o vencimento, mais um prêmio **constante**. Se for verdade, as forwards são boas previsões dos juros futuros, e uma curva inclinada só reflete altas esperadas. O carry seria compensado exatamente pela perda de preço.

**O que os dados mostram:**
- **Campbell e Shiller (1991):** com a curva inclinada, o juro curto até sobe depois, mas o **juro longo cai**, o contrário do que a teoria prevê.[^campbell1991]
- **Fama e Bliss (1987)** e **Cochrane e Piazzesi (2005):** as taxas forward preveem o **excesso de retorno** dos títulos. Com o fator "tenda" de Cochrane e Piazzesi, o R² chega a ~43% no horizonte de um ano.[^cochrane2005]
- **Koijen et al. (2018):** o carry dos títulos (inclinação mais roll-down) prevê retornos em vários países.[^koijen2018]

**Tradução para o trader:**
- As forwards **superestimam** os juros futuros, em média. Receber a forward costuma pagar, porque a curva embute [prêmio de prazo](term-premium.md).
- Uma curva inclinada tem **carry positivo** para quem fica na ponta longa, e esse carry não costuma ser "devolvido" pelo preço.
- O prêmio **varia** e é maior em recessões. Em choques de inflação ou crises de liquidez, a ponta longa pode perder muito.

**Na wiki:** é a base econômica de [Curva inclinada paga para ficar na ponta longa](../regras/curva/curva-inclinada-paga-ponta-longa.md). Também explica por que o livro de Willer diz que [carry negativo não impede um receiver](carry.md).

[^campbell1991]: Campbell & Shiller (1991), *Review of Economic Studies* 58(3).
[^cochrane2005]: Cochrane & Piazzesi (2005), *American Economic Review* 95(1).
[^koijen2018]: Koijen, Moskowitz, Pedersen & Vrugt (2018), *Journal of Financial Economics* 127(2).
