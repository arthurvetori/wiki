---
type: Trading Rule
title: "Market maker ajusta as cotações pelo estoque, não só pelo mid"
description: "Quem provê liquidez deve deslocar bid e ask contra o estoque acumulado (preço de reserva) e alargar o spread com volatilidade e incerteza. Cotar sempre em torno do mid acumula risco direcional."
tags: [market-making, estoque, avellaneda-stoikov, selecao-adversa]
x-wiki-asset-class: [quant-microestrutura]
x-wiki-trade-types: [market-making, reversao-curto-prazo]
sources:
  - id: arbest
    resource: ../../fontes/arbitragem-estatistica-e-microestrutura.md
    title: "Referências de arbitragem estatística e microestrutura"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Market maker ajusta as cotações pelo estoque, não só pelo mid

> **Regra:**
> 1. Cote em torno do **preço de reserva** `r = s − q·γ·σ²·(T−t)`: comprado em estoque, baixe as duas cotações.
> 2. Alargue o spread quando a volatilidade sobe ou o fluxo fica tóxico (seleção adversa).
> 3. Tenha limites de estoque e pare de cotar em eventos.

## Por que funciona
O lucro do market maker é o spread menos a perda com o estoque e com informados. Deslocar as cotações faz o mercado devolver o estoque ao zero sem pagar o spread inteiro.

## Evidência
Avellaneda e Stoikov (2008) derivam o preço de reserva e o spread ótimos com aversão a risco e chegada exponencial de ordens.[^as2008] Glosten e Milgrom (1985) mostram que parte do spread paga a seleção adversa.[^gm1985]

## Ressalvas
O modelo ignora tick mínimo, prioridade de fila, taxas e rebates, e a dinâmica real do livro. Serve como ponto de partida, não como sistema pronto.

Implementação: `avellaneda_stoikov_quotes` em [`quant.py`](../../codigo/quant.py).

[^as2008]: Avellaneda e Stoikov (2008), *Quantitative Finance* 8(3).
[^gm1985]: Glosten e Milgrom (1985), *Journal of Financial Economics* 14(1).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Market making](../../trades/market-making.md), [Reversão de curto prazo](../../trades/reversao-curto-prazo.md)
<!-- /trades:auto -->
