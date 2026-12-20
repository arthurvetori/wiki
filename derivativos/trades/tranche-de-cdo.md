---
type: Trade Type
title: "Tranches de CDO (sintético)"
description: "Fatias de risco de uma carteira de créditos (ou de CDS, no sintético) com prioridades diferentes nas perdas. O preço depende criticamente da correlação de default, modelada pela cópula gaussiana de um fator."
tags: [cdo, tranches, correlacao, copula-gaussiana, credito-estruturado]
x-wiki-asset-class: [credito]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Tranches de CDO (sintético)

**Estrutura (caps. 8 e 25):** as perdas da carteira atingem primeiro a **equity**, depois a **mezanino** e por fim a **sênior**. No **CDO sintético**, as tranches são definidas sobre uma carteira de referência de CDS.[^hull2022]

**Correlação:** com correlação **alta**, a sênior fica mais arriscada (perdas grandes juntas) e a equity, menos. Com correlação **baixa**, o contrário. O modelo padrão é a **cópula gaussiana de um fator**, com a "correlação implícita" cotada por tranche, que gera um *correlation smile*.

**Lição de 2007:** a correlação subestimada nos ABS CDOs fez "AAA" virar perda grande. Veja [securitização e crise](../conceitos/securitizacao-e-crise-de-2007.md).

## Regras que usam este trade

<!-- regras:auto -->
* [Use probabilidades neutras ao risco no preço (CVA) e reais nos cenários (PFE, credit VaR)](../regras/xva/probabilidade-neutra-ao-risco-no-preco-real-no-cenario.md) - As probabilidades de default implícitas nos spreads são bem maiores que as históricas. Para apreçar CVA e CDS, use as neutras ao risco; para limites, PFE e credit VaR, as reais.
<!-- /regras:auto -->

[^hull2022]: Hull (2022).
