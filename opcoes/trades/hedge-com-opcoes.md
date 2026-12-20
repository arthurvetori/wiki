---
type: Trade Type
title: "Hedge com opções (put protetora e venda coberta)"
description: "Put comprada sobre uma posição comprada (seguro) ou call vendida contra ela (venda coberta, que troca alta por renda). As duas mudam o perfil de risco, não o eliminam."
tags: [hedge, put-protetora, covered-call, seguro]
x-wiki-asset-class: [opcoes-geral]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Hedge com opções (put protetora e venda coberta)

**Put protetora:** ativo + put. Define uma perda máxima e mantém o ganho. O custo é o prêmio: um seguro que, em média, sai caro (veja [Opções são caras em média](../regras/volatilidade/opcoes-caras-em-media.md)).

**Venda coberta (covered write):** ativo − call. Recebe o prêmio e abre mão da alta acima do strike. Equivale a uma **put vendida** (pela [paridade](../conceitos/paridade-put-call.md)): a proteção contra queda se limita ao prêmio.

**Natenberg (cap. 17):**
- Escolha o strike conforme a visão de vol: com a implícita **alta**, a venda coberta é mais atrativa; com a implícita **baixa**, a put protetora fica mais barata.
- Estruturas mais complexas (collars, ratios) servem para reduzir o custo ou a volatilidade da carteira.
- **Portfolio insurance** (replicar a put por hedge dinâmico) falha quando o mercado salta: não há tempo para ajustar.

Veja também [Collar e seagull](collar.md).

## Regras que usam este trade

<!-- regras:auto -->
* [Opções são caras em média, mas o seguro às vezes paga](../regras/volatilidade/opcoes-caras-em-media.md) - Na maior parte do tempo, a vol implícita fica acima da realizada que vem depois: vender vol paga em média. Mas os poucos episódios em que a implícita fica muito abaixo geram perdas grandes.
<!-- /regras:auto -->
