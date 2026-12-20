---
type: Trade Type
title: "Hedge com futuros (curto ou comprado)"
description: "Vender futuros para proteger quem tem o ativo, ou comprar para quem vai comprá-lo, na razão de mínima variância. Troca risco de preço por risco de base."
tags: [hedge, futuros, risco-de-base, minima-variancia]
x-wiki-asset-class: [derivativos-geral]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Hedge com futuros (curto ou comprado)

**Montagem (cap. 3):** hedge **vendido** se você perde com a queda do preço e **comprado** se perde com a alta. A quantidade é `N* = h*·Q_A/Q_F`, com `h* = ρσ_S/σ_F`. Veja [hedge com futuros](../conceitos/hedge-com-futuros.md).[^hull2022]

**Riscos:** **base** (o ativo ou a data não batem com o contrato), **caixa** das margens diárias (em rolagens longas) e **contábil/político** (o hedge perde quando o ativo ganha).

## Regras que usam este trade

<!-- regras:auto -->
* [Cuidado com o hedger que vira especulador](../regras/licoes/hedger-que-vira-especulador.md) - Muitos desastres começaram com hedgers que, depois de ganhar, passaram a apostar. Meça o hedge contra a exposição que ele cobre e alarme quando a posição em derivativos passar dela.
* [Derivativos exigem política clara e controles internos independentes](../regras/licoes/politica-clara-e-controles.md) - A lição central dos desastres com derivativos: a diretoria deve definir por escrito como e quanto se pode tomar de risco, e controles independentes devem medir e limitar as posições diariamente.
* [O hedge ótimo não é 1:1: use a razão de mínima variância](../regras/hedge/hedge-otimo-nao-e-um-para-um.md) - Quando o ativo hedgeado não é exatamente o do futuro, a razão que minimiza a variância é ρσS/σF. Hedgear 1:1 deixa risco desnecessário; o risco de base sempre sobra.
* [Rebalanceie o delta todo dia; monitore gamma e vega e corte se crescerem](../regras/hedge/delta-diario-gamma-e-vega-monitorados.md) - Na prática, as mesas zeram o delta pelo menos diariamente com o ativo, mas raramente mantêm gamma e vega neutros, que exigem outras opções. Elas monitoram esses números e reduzem a posição quando passam dos limites.
* [Rolar hedges longos com futuros curtos gera risco de caixa (Metallgesellschaft)](../regras/hedge/rolagem-gera-risco-de-caixa.md) - Um hedge de compromisso longo feito com futuros curtos rolados pode ser correto economicamente e ainda assim quebrar a empresa pelas chamadas de margem. Planeje a liquidez, não só o P&L.
* [Use expected shortfall além do VaR](../regras/risco-de-mercado/use-expected-shortfall-alem-do-var.md) - O VaR diz o limite de perda com X% de confiança, mas nada sobre o tamanho da cauda, e não é subaditivo. O ES (perda média além do VaR) corrige as duas coisas e é o padrão de Basileia para risco de mercado.
<!-- /regras:auto -->

[^hull2022]: Hull (2022).
