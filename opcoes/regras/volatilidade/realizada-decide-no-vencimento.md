---
type: Trading Rule
title: "No vencimento, só a vol realizada importa"
description: "Quanto mais tempo a posição fica aberta com hedge de delta, mais o resultado depende da vol realizada e menos da implícita. Até o vencimento, a implícita só muda a marcação no meio do caminho."
tags: [vol-realizada, vol-implicita, hedge-dinamico, gamma]
x-wiki-asset-class: [opcoes-geral]
x-wiki-trade-types: [straddle, strangle, variance-swap]
x-wiki-book-section: "8, 20"
sources:
  - id: natenberg2015
    resource: ../../fontes/natenberg-2015-option-volatility-pricing.md
    title: "Natenberg (2015), cap. 8, 20"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# No vencimento, só a vol realizada importa

> **Regra:** antes de comprar ou vender vol, decida **por quanto tempo** vai ficar na posição.
> - **Posição curta no tempo:** você está apostando na **vol implícita** (vega).
> - **Até o vencimento, com hedge de delta:** você está apostando na **vol realizada** (gamma contra theta). As mudanças da implícita no caminho deixam de importar para o resultado final, mas continuam afetando caixa, margem e marcação.

## Por que funciona
O P&L de uma posição delta-neutra é `½ Γ S² (σ²_real − σ²_impl) dt` a cada instante. Somado até o vencimento, só sobra a diferença entre realizada e implícita **paga**. Veja [hedge dinâmico](../../conceitos/hedge-dinamico.md).

## Evidência (exemplo de Natenberg)
Straddle ATM de 8 semanas comprado a 20% de vol:
- A implícita sobe para 22% **devagar**, em 3 semanas, com o preço parado: o theta come o ganho e há **perda**.
- A implícita **cai** para 18%, mas o ativo anda 5% para qualquer lado: o gamma compensa e há **lucro**.[^natenberg2015]

## Ressalvas
- Na prática, muitas posições são fechadas antes do vencimento por causa da implícita (limites de risco, capital, alvo atingido). Natenberg lembra que, no mundo real, a implícita pode fazer ou desfazer uma estratégia.
- O resultado depende do caminho: o gamma pondera os movimentos.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Straddle](../../trades/straddle.md), [Strangle](../../trades/strangle.md), [Variance swap e contratos de volatilidade](../../trades/variance-swap.md)
<!-- /trades:auto -->

[^natenberg2015]: Natenberg (2015), cap. 8, 20.
