---
type: Trade Type
title: "Market making"
description: "Ficar no livro de ofertas cotando compra e venda e ganhar o spread, controlando o estoque e o risco de negociar com quem sabe mais. A base dos HFTs e das mesas de liquidez."
tags: [market-making, hft, livro-de-ofertas, microestrutura, avellaneda-stoikov]
x-wiki-asset-class: [quant-microestrutura]
sources:
  - id: arbest
    resource: ../fontes/arbitragem-estatistica-e-microestrutura.md
    title: "Referências de arbitragem estatística e microestrutura"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Market making

**Receita e custos:** o market maker ganha o spread e rebates da bolsa; perde com **seleção adversa** (quem cruza o spread sabe mais, Glosten-Milgrom)[^gm1985] e com **risco de estoque** (o preço anda contra a posição acumulada).

**Modelo de Avellaneda-Stoikov (2008):**[^as2008]
- **preço de reserva:** `r = s − q·γ·σ²·(T−t)`. Com estoque comprado (q > 0), o market maker baixa as cotações para vender mais e comprar menos;
- **spread total:** `γσ²(T−t) + (2/γ)·ln(1 + γ/k)`, maior com mais aversão a risco γ, mais volatilidade σ e menor intensidade de ordens k.

**Na prática:**
- Velocidade importa para não ser "atropelado" por cotações desatualizadas.
- Sinais de curto prazo (desequilíbrio do livro, fluxo de ordens) desviam as cotações para reduzir a seleção adversa.
- Limites de estoque e corte de cotação em eventos (notícias, leilões).

Implementação: `avellaneda_stoikov_quotes` em [`quant.py`](../codigo/quant.py).

[^as2008]: Avellaneda e Stoikov (2008), *Quantitative Finance* 8(3).
[^gm1985]: Glosten e Milgrom (1985), *Journal of Financial Economics* 14(1).

## Regras que usam este trade

<!-- regras:auto -->
* [Market maker ajusta as cotações pelo estoque, não só pelo mid](../regras/execucao-e-risco/market-maker-cota-pelo-estoque.md) - Quem provê liquidez deve deslocar bid e ask contra o estoque acumulado (preço de reserva) e alargar o spread com volatilidade e incerteza. Cotar sempre em torno do mid acumula risco direcional.
<!-- /regras:auto -->
