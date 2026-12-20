---
type: Trading Rule
title: "Colateral não zera a exposição (e gatilhos de rebaixamento falham quando mais se precisa)"
description: "Mesmo com CSA de threshold zero, sobra exposição pelo movimento no período de margem de risco e pelo excesso de colateral postado. Gatilhos de rebaixamento falham em saltos e quando muitos credores os acionam juntos (AIG, 2008)."
tags: [colateral, csa, mpor, gatilho-de-rebaixamento, aig]
x-wiki-asset-class: [derivativos-geral]
x-wiki-trade-types: [colateralizacao-csa, compensacao-central]
x-wiki-book-section: "9.1, 24.7"
sources:
  - id: hull2022
    resource: ../../fontes/hull-2022-options-futures-derivatives.md
    title: "Hull (2022), seção 9.1, 24.7"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Colateral não zera a exposição (e gatilhos de rebaixamento falham quando mais se precisa)

> **Regra:**
> - Modele a exposição com **período de margem de risco** de 10 a 20 dias: o inadimplente para de postar e de devolver colateral antes do encerramento.
> - Conte como exposição o **excesso de colateral que você postou** (ele pode não voltar).
> - Não confie em **gatilhos de rebaixamento** como substituto do colateral.

## Evidência (Hull)
- Os quatro casos da seção 24.7: com valores de 50 e −50 e colateral defasado de 45 ou 55, sobram exposições de **5** em dois dos casos.
- **AIG (2008):** muitos contratos só exigiam colateral se o rating caísse abaixo de AA. Quando a AIG foi rebaixada, recebeu chamadas de todos ao mesmo tempo e só não quebrou por um resgate governamental.[^hull2022]

## Ressalvas
- Haircuts, ativos elegíveis e disputas de valor também afetam a cobertura.
- Nas CCPs, o risco residual vem da própria CCP e da mutualização no fundo de garantia.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Colateralização via CSA](../../trades/colateralizacao-csa.md), [Compensação central (CCP) contra bilateral](../../trades/compensacao-central.md)
<!-- /trades:auto -->

[^hull2022]: Hull (2022), seção 9.1, 24.7.
