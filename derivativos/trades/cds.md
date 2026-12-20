---
type: Trade Type
title: "Credit default swap (CDS)"
description: "Seguro contra o default de uma entidade de referência: o comprador paga um spread periódico e recebe a perda (face − valor recuperado) se houver evento de crédito. O spread par é aproximadamente λ(1 − R)."
tags: [cds, credito, hazard-rate, protecao]
x-wiki-asset-class: [credito]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Credit default swap (CDS)

**Mecânica (cap. 25):** o comprador de proteção paga o **spread** (em bp por ano, trimestral) até o vencimento ou o default. No default, recebe `face − valor do título entregável` (liquidação física ou por leilão). O spread já pago no período corre até a data do default.[^hull2022]

**Apreçamento:** spread par = VP da perna de proteção / VP da anuidade de prêmio. Com intensidade constante, **spread ≈ λ(1 − R)** (implementado em `cds_par_spread`).

**Variantes:** CDS forward, opção sobre CDS (as duas deixam de existir se houver default antes), **k-th to default** (cesta), índices (CDX, iTraxx).

**Usos:** hedge de crédito, apostas em spread e **hedge de CVA**. Veja [Hedge de CVA](hedge-de-cva.md) e a [curva de CDS](../../macro-trading/trades/cds-curva.md) em macro-trading.

## Regras que usam este trade

<!-- regras:auto -->
* [Cuidado com o wrong-way risk: a exposição sobe quando o default fica mais provável](../regras/xva/cuidado-com-wrong-way-risk.md) - O cálculo padrão de CVA supõe independência entre exposição e default. Quando os dois são positivamente correlacionados (wrong-way), a CVA real é maior; ajuste o modelo, cobre mais ou evite a operação.
* [Use probabilidades neutras ao risco no preço (CVA) e reais nos cenários (PFE, credit VaR)](../regras/xva/probabilidade-neutra-ao-risco-no-preco-real-no-cenario.md) - As probabilidades de default implícitas nos spreads são bem maiores que as históricas. Para apreçar CVA e CDS, use as neutras ao risco; para limites, PFE e credit VaR, as reais.
<!-- /regras:auto -->

[^hull2022]: Hull (2022).
