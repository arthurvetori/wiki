---
type: Trade Type
title: "Venda sistemática de volatilidade"
description: "Vender variância ou opções de índice, hedgeadas no delta, para coletar o prêmio entre a volatilidade implícita e a realizada. Ganhos frequentes e pequenos, perdas raras e enormes."
tags: [volatilidade, prêmio-de-variancia, variance-swap, short-vol, opcoes]
x-wiki-asset-class: [quant-multiativos]
sources:
  - id: arbest
    resource: ../fontes/arbitragem-estatistica-e-microestrutura.md
    title: "Referências de arbitragem estatística e microestrutura"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Venda sistemática de volatilidade

**Montagem:** vender variance swaps ou straddles/strangles de índice, rolando mensalmente, com hedge de delta; ou vender puts cobertas (índices PUT, BXM).

**Evidência:** a variância implícita de índices fica, em média, acima da realizada; o vendedor de variância ganha a diferença (Carr e Wu, 2009).[^cw2009] Opções de índice compradas e hedgeadas no delta perdem em média, o que mostra um prêmio de risco de volatilidade negativo (Bakshi e Kapadia, 2003).[^bk2003]

**Perfil:** o retorno parece o de vender um seguro: assimetria muito negativa e curtose alta; Sharpe histórico alto até um evento extremo (out/2008, ago/2015, fev/2018, mar/2020). Em fevereiro de 2018 produtos alavancados vendidos em VIX perderam quase tudo num único dia.

**Gestão:**
- Dimensionar pela **perda num cenário extremo**, não pela volatilidade ([regra](../regras/execucao-e-risco/venda-de-vol-se-dimensiona-pela-cauda.md)).
- Preferir estruturas com perda limitada (spreads de opções) ou combinar com estratégias que ganham em crises ([trend following](trend-following.md)).

Veja a mecânica das opções em [opções](../../opcoes/index.md).

[^cw2009]: Carr e Wu (2009), *Review of Financial Studies* 22(3).
[^bk2003]: Bakshi e Kapadia (2003), *Review of Financial Studies* 16(2).

## Regras que usam este trade

<!-- regras:auto -->
* [Use trend following como proteção em crises longas, não em quedas instantâneas](../regras/fatores/tendencia-protege-em-crises-longas.md) - Trend following historicamente ganhou nas grandes crises que duram meses, porque tem tempo de virar vendido. Em quedas de um dia (gap) não protege. Use como diversificador, não como seguro.
* [Venda de volatilidade se dimensiona pela cauda, não pelo Sharpe](../regras/execucao-e-risco/venda-de-vol-se-dimensiona-pela-cauda.md) - Vender variância tem Sharpe histórico alto porque as perdas são raras. Dimensione pela perda num choque extremo (VIX dobrando ou triplicando num dia) e prefira estruturas com perda limitada.
<!-- /regras:auto -->
