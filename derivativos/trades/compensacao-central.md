---
type: Trade Type
title: "Compensação central (CCP) contra bilateral"
description: "Decidir se um derivativo vai para uma CCP (margem inicial e de variação, netting multilateral) ou fica bilateral (CSA, CVA, margem inicial bilateral). A escolha troca risco de contraparte por custo de margem (MVA)."
tags: [ccp, compensacao-central, margem, csa, mva, cva]
x-wiki-asset-class: [xva]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Compensação central (CCP) contra bilateral

**Contexto (caps. 2 e 9):** desde a crise, os derivativos padrão entre instituições financeiras são **obrigatoriamente** compensados em CCPs. Os demais exigem margem bilateral (variação e inicial, regras BCBS-IOSCO).[^hull2022]

| | CCP | Bilateral sem colateral | Bilateral com CSA e margem inicial |
|---|---|---|---|
| Risco de contraparte (CVA) | baixo (risco residual da CCP) | **alto** | baixo |
| Margem inicial (MVA) | sim, com netting **dentro da CCP** | não | sim (SIMM) |
| Financiamento (FVA) | margem de variação diária remunerada | **FVA** pela falta de colateral | baixo |

**Ponto do livro:** se as duas pontas de um hedge (cliente e banco) estão na **mesma** CCP, elas se compensam e quase não geram margem. Se uma ponta é bilateral sem colateral e a outra está na CCP, surgem **MVA** e **FVA**. Veja [MVA](../xva/mva.md) e [FVA](../xva/fva.md).

## Regras que usam este trade

<!-- regras:auto -->
* [Colateral não zera a exposição (e gatilhos de rebaixamento falham quando mais se precisa)](../regras/xva/colateral-nao-zera-exposicao.md) - Mesmo com CSA de threshold zero, sobra exposição pelo movimento no período de margem de risco e pelo excesso de colateral postado. Gatilhos de rebaixamento falham em saltos e quando muitos credores os acionam juntos (AIG, 2008).
* [No FVA e no MVA, use o custo de financiamento marginal, não o custo médio do banco](../regras/xva/fva-mva-custo-marginal-nao-medio.md) - Margem e posições hedgeadas são investimentos de baixíssimo risco: o retorno exigido sobre elas fica perto da taxa livre de risco. Cobrar o custo médio de captação superestima FVA e MVA e empurra o banco para o risco.
* [O KVA e o debate de Modigliani-Miller: cobre o capital, mas saiba o que está cobrando](../regras/xva/kva-e-o-debate-modigliani-miller.md) - Praticantes cobram o retorno exigido pelos acionistas (por exemplo, 15%) sobre o capital incremental. A teoria diz que mais capital torna o banco menos arriscado e baixa o custo marginal do capital. Use o KVA como alocação, não como verdade econômica.
<!-- /regras:auto -->

[^hull2022]: Hull (2022).
