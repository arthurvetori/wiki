---
type: Trade Type
title: "Carry trade em FX"
description: "Comprar moedas de juro alto financiadas em moedas de juro baixo; na forma simples (contra o USD) não rende desde 2011."
tags: [carry, funding, jpy, eur]
x-wiki-asset-class: [emfx]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Carry trade em FX

**O que é:** ficar **comprado em moedas de juro alto** e **vendido em moedas de juro baixo**, ganhando o diferencial (o [carry](../conceitos/carry.md)) se o câmbio não andar contra.

## O que o livro recomenda
- **Funding em JPY ou EUR**, não só em USD.
- **Ranking por carry/vol** e posições ponderadas por vol.
- **Cortar** quando a vol implícita global sobe. Juntar com a **melhora da balança comercial**.
- Com vol muito baixa, o carry funciona. Comprar EMFX com vol alta perde dinheiro.

## Regras que usam este trade

<!-- regras:auto -->
* [Alta de juros de emergência funciona se a moeda já estiver barata](../regras/emfx-eventos/alta-emergencial-de-juros.md) - Altas de emergência valorizam o FX por cerca de 10 dias e depois o estabilizam; só funcionam se a moeda já desvalorizou muito (mais de 30 desvios-padrão diários em 100 dias) e está barata pelo REER.
* [Carry trade: financie em JPY e ajuste por volatilidade](../regras/emfx/carry-funding-jpy-vol-ajustado.md) - O carry simples financiado em USD não gerou lucro desde 2011; financiar em JPY/EUR, ajustar por volatilidade e cortar com vol implícita global em alta melhora o resultado.
* [Conta corrente: olhe a melhora, não o nível](../regras/emfx/conta-corrente-melhora-nao-nivel.md) - Comprar superavitários e vender deficitários perde dinheiro (é o oposto do carry); combinar o rank de carry com a melhora de 6 meses na balança comercial funciona.
* [Volatilidade é inimiga: vol baixa é boa para EMFX](../regras/emfx/volatilidade-inimiga.md) - Comprar EMFX com vol implícita no top 5% perde dinheiro; comprar com vol no piso ganha. Com vol baixa, expresse a visão otimista com opções.
<!-- /regras:auto -->
