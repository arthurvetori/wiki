---
type: Trade Type
title: "Colateralização via CSA"
description: "Negociar um Credit Support Annex (threshold, montante mínimo, tipos de colateral, haircuts, remuneração) para reduzir a exposição de contraparte. Reduz o CVA e o FVA, mas cria risco operacional e de liquidez."
tags: [csa, colateral, threshold, haircut, exposicao]
x-wiki-asset-class: [xva]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Colateralização via CSA

**Elementos (caps. 9 e 24):** o CSA define o **threshold** (exposição sem colateral), o montante mínimo de transferência, os ativos elegíveis, os **haircuts** e a remuneração do caixa (≈ taxa overnight).[^hull2022]

**Efeitos:**
- A exposição cai para o movimento durante o **período de margem de risco**. Veja [exposição](../xva/exposicao-e-netting.md).
- O desconto passa a ser à taxa do colateral (≈ OIS) e o FVA cai.
- **Gatilhos de rebaixamento** (colateral só se o rating cair) são frágeis: veja o caso AIG em [Colateral não zera a exposição](../regras/xva/colateral-nao-zera-exposicao.md).

**Riscos que surgem:** chamadas de margem em estresse (liquidez), disputas de valor e **wrong-way risk** do colateral (por exemplo, títulos do próprio país da contraparte).

## Regras que usam este trade

<!-- regras:auto -->
* [CVA é do portfólio com a contraparte, não da operação](../regras/xva/cva-e-do-portfolio-nao-do-trade.md) - Por causa do netting, a CVA (e a DVA) só faz sentido no netting set inteiro. Uma operação nova pode aumentar ou reduzir a CVA: cobre o efeito incremental, simulado sobre as trajetórias já guardadas.
* [Colateral não zera a exposição (e gatilhos de rebaixamento falham quando mais se precisa)](../regras/xva/colateral-nao-zera-exposicao.md) - Mesmo com CSA de threshold zero, sobra exposição pelo movimento no período de margem de risco e pelo excesso de colateral postado. Gatilhos de rebaixamento falham em saltos e quando muitos credores os acionam juntos (AIG, 2008).
* [Cuidado com o wrong-way risk: a exposição sobe quando o default fica mais provável](../regras/xva/cuidado-com-wrong-way-risk.md) - O cálculo padrão de CVA supõe independência entre exposição e default. Quando os dois são positivamente correlacionados (wrong-way), a CVA real é maior; ajuste o modelo, cobre mais ou evite a operação.
* [No FVA e no MVA, use o custo de financiamento marginal, não o custo médio do banco](../regras/xva/fva-mva-custo-marginal-nao-medio.md) - Margem e posições hedgeadas são investimentos de baixíssimo risco: o retorno exigido sobre elas fica perto da taxa livre de risco. Cobrar o custo médio de captação superestima FVA e MVA e empurra o banco para o risco.
<!-- /regras:auto -->

[^hull2022]: Hull (2022).
