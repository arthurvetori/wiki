---
type: Trade Type
title: "Linkers e breakeven de inflação"
description: "Títulos indexados à inflação (como NTN-B e Udibono) e a troca entre nominal e linker; o breakeven é o nominal menos o real."
tags: [linkers, breakeven, inflacao, ntn-b, udibono]
x-wiki-asset-class: [em-rates]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Linkers e breakeven de inflação

**O que é:** um **linker** paga juro real mais a inflação (no Brasil, NTN-B; no México, Udibono). O **breakeven** é o juro nominal menos o juro real, ou seja, a inflação implícita.
- **Comprar breakeven** (comprar inflação) = comprar o linker e vender o nominal com a mesma duration.
- **Vender breakeven** = o contrário.

## Quando usar (segundo o livro)
- **Linkers alavancados** em vez de nominais: IR maior (1,62 contra 1,47).
- **Prefira linkers:** commodities em alta, EMFX caindo, ciclos de alta (a partir do último corte).
- **Prefira nominais:** ciclos de corte e ralis dos UST.
- **Compre breakeven:** abaixo do centro da meta, 3 a 3,5 pp abaixo do CPI corrente, ou abaixo da pesquisa de expectativas (Brasil).

## Regras que usam este trade

<!-- regras:auto -->
* [Compre linkers e durma tranquilo: alavanque juros reais](../regras/linkers/comprar-linkers.md) - Os linkers EM têm IR maior que os nominais (1,62 contra 1,47) por terem menos volatilidade e cair menos nas quedas; quem pode se alavancar deve preferir linkers alavancados.
* [Credibilidade e incerteza de inflação definem o nível do prêmio](../regras/curva/incerteza-inflacao-eleva-term-premium.md) - Onde a incerteza de inflação é alta (BC pouco crível, pouca independência), o prêmio de prazo é estruturalmente maior. Ganhos de credibilidade comprimem o prêmio e achatam a curva; perdas fazem bear steepening.
* [Quando trocar nominal por linker](../regras/linkers/nominal-vs-linker-por-ciclo.md) - Prefira nominais em ciclos de corte e com os UST subindo; prefira linkers com commodities em alta, EMFX em queda e, em menor grau, em ciclos de alta.
* [Valuation de breakeven: meta, inflação corrente e pesquisas](../regras/linkers/valuation-breakeven.md) - Compre inflação quando o breakeven de 5 anos cair abaixo do centro da meta ou ficar 3-3,5 pp abaixo da inflação corrente; venda quando ficar 1,5-2,5 pp acima. No Brasil, breakeven de 4 anos abaixo da pesquisa de 1 ano é sinal de compra.
<!-- /regras:auto -->
