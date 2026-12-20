---
type: Trade Type
title: "Trade de spread de swap"
description: "Aposta na abertura ou no fechamento do spread entre a taxa swap e a par yield soberana do mesmo prazo, usando o z-score do spread para identificar extremos."
tags: [swap-spread, credito, valor-relativo, z-score]
x-wiki-asset-class: [renda-fixa]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Trade de spread de swap

**Leitura (cap. 8.2.2):** spread de swap **alto** = crédito bancário "barato"; **baixo** = "caro".

**Cálculo correto:** taxa swap − **par yield ajustada** da curva soberana de mesmo prazo, tirada de uma [curva zero](../conceitos/curva-zero.md). Não use a yield de um título específico: o prazo não é constante e há efeitos de benchmark e de títulos fora do benchmark.

**Exemplo do livro:** spread de 10 anos em 40 bp, com média de 60 dias de 25 bp e desvio de 5 bp, dá z = 3 (barato). Compre um corporate AA de 10 anos e venda o Treasury de 10 anos. Três meses depois, com o spread em 20 bp e z = −2,5, desmonte com lucro.[^martellini2003]

Veja [Opere o spread de swap por z-score](../regras/gestao-ativa/opere-spread-de-swap-por-z-score.md) e o [asset swap](../../macro-trading/trades/asset-swap.md).

## Regras que usam este trade

<!-- regras:auto -->
* [Analise corporates contra a curva de swap, não contra Treasuries](../regras/credito/analise-corporates-contra-swap.md) - O spread sobre swap isola o prêmio de crédito específico do emissor e evita o erro de modelo de escolher uma curva soberana. Use-o para rich/cheap entre corporates.
* [Opere o spread de swap por z-score, medido contra a par yield ajustada](../regras/gestao-ativa/opere-spread-de-swap-por-z-score.md) - Spread de swap alto em relação à própria história indica crédito barato; baixo, caro. Meça contra a par yield da curva soberana ajustada, nunca contra a yield de um título específico.
<!-- /regras:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003).
