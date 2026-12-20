---
type: Trading Rule
title: "Venda de volatilidade se dimensiona pela cauda, não pelo Sharpe"
description: "Vender variância tem Sharpe histórico alto porque as perdas são raras. Dimensione pela perda num choque extremo (VIX dobrando ou triplicando num dia) e prefira estruturas com perda limitada."
tags: [volatilidade, risco-de-cauda, short-vol, dimensionamento]
x-wiki-asset-class: [quant-multiativos]
x-wiki-trade-types: [venda-de-volatilidade, trend-following]
sources:
  - id: arbest
    resource: ../../fontes/arbitragem-estatistica-e-microestrutura.md
    title: "Referências de arbitragem estatística e microestrutura"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Venda de volatilidade se dimensiona pela cauda, não pelo Sharpe

> **Regra:**
> 1. Defina o tamanho pela perda no **cenário extremo** (por exemplo, volatilidade implícita triplicando e índice caindo 10% num dia), limitada a uma fração do capital.
> 2. Prefira estruturas com perda máxima conhecida (spreads de opções) a variance swaps vendidos nus.
> 3. Combine com estratégias que ganham em crises.

## Por que funciona
O prêmio existe porque o vendedor absorve as crises. O Sharpe medido em anos calmos subestima o risco; a cauda é que decide a sobrevivência.

## Evidência
- Carr e Wu (2009): o prêmio de variância em índices é grande e variável no tempo.[^cw2009]
- Bakshi e Kapadia (2003): opções de índice hedgeadas no delta perdem em média, o que confirma o prêmio.[^bk2003]
- Fevereiro de 2018: produtos vendidos em volatilidade alavancados perderam quase tudo num dia quando o VIX mais que dobrou.

## Ressalvas
Estruturas com perda limitada coletam menos prêmio. O prêmio também varia: é maior logo depois de choques, justamente quando é mais difícil assumir risco. Veja [venda de volatilidade](../../trades/venda-de-volatilidade.md) e [opções](../../../opcoes/index.md).

[^cw2009]: Carr e Wu (2009), *Review of Financial Studies* 22(3).
[^bk2003]: Bakshi e Kapadia (2003), *Review of Financial Studies* 16(2).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Venda sistemática de volatilidade](../../trades/venda-de-volatilidade.md), [Trend following (time-series momentum)](../../trades/trend-following.md)
<!-- /trades:auto -->
