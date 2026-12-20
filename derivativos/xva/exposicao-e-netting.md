---
type: Concept
title: "Exposição de contraparte: EE, PFE, netting, colateral e período de margem de risco"
description: "Exposição é max(V, 0) no default. Netting soma as operações antes do max; colateral reduz a exposição, mas não a zera por causa do período de margem de risco. EE alimenta o CVA; PFE alimenta limites."
tags: [exposicao, ee, epe, pfe, netting, colateral, csa, mpor, cure-period]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
  - id: xva-refs
    resource: ../fontes/referencias-xva-e-regulacao.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Exposição de contraparte: EE, PFE, netting, colateral e período de margem de risco

## Definições (cap. 24.7)
- **Exposição** no default = `max(V, 0)`, onde `V` é o valor do portfólio para o banco. Se `V < 0`, o banco paga integralmente e não perde.
- **EE (expected exposure):** média de `max(V,0)` nas simulações em cada data. Entra no [CVA](cva.md).
- **ENE (expected negative exposure):** média de `min(V,0)`. Entra no [DVA](dva.md) e no benefício de financiamento ([FVA](fva.md)).
- **PFE (peak / potential future exposure):** um percentil alto (por exemplo, 97,5%) da exposição. Serve para **limites**. Hull observa que, por ser uma medida de cenário, deveria usar probabilidades reais.[^hull2022]
- **EPE** e **EEPE:** médias temporais da EE, usadas em capital.

## Netting
Um **ISDA Master Agreement** faz todas as operações com a contraparte valerem como **uma só** no default. Exemplo do livro: três operações de +10, +30 e −25 têm exposição de **40** sem netting e de **15** com netting.

## Colateral (CSA)
O **Credit Support Annex** define quanto colateral postar (threshold, montante mínimo de transferência) e em que forma (caixa, que rende ~overnight, ou títulos com **haircut**).
- **Período de margem de risco (cure period):** supõe-se que o inadimplente **para de postar** colateral (e de devolver o excesso) `c` dias antes do encerramento (tipicamente 10 ou 20).
- Os quatro casos do livro (CSA bilateral de threshold zero, `c` = 20 dias):

| V em t | V em t − c | Exposição |
|---|---|---|
| 50 | 45 | 5 (colateral de 45) |
| 50 | 55 | 0 |
| −50 | −45 | 0 |
| −50 | −55 | **5** (o excesso postado não volta) |

- **Gatilhos de rebaixamento:** exigem colateral se o rating cair. Não protegem de saltos (A → default) e falham quando muitos credores os acionam ao mesmo tempo (caso AIG). Veja [Colateral não zera a exposição](../regras/xva/colateral-nao-zera-exposicao.md).

## Compensação central
Os derivativos padrão entre instituições financeiras vão para **CCPs**, com margem de variação e **inicial**. O risco de contraparte cai, mas surge o custo da margem: o [MVA](mva.md). Veja [Compensação central](../trades/compensacao-central.md).

## Implementação
```python
from derivativos import netted_exposure, collateralized_exposure, simulate_forward_mtm, exposure_profile
netted_exposure([10, 30, -25])                 # (15, 40)
collateralized_exposure(-50, -55)              # 5
ee, ene, pfe = exposure_profile(simulate_forward_mtm(1600, 1500, 0.2, 0.05, 2.0, [0.5, 1, 1.5]))
```
Os testes reproduzem o exemplo de netting, os quatro casos de colateral e conferem o EE de Monte Carlo contra a fórmula analítica. Código em [`derivativos.py`](../codigo/derivativos.py).

[^hull2022]: Hull (2022), caps. 9 e 24.7.
