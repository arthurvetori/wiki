---
type: Trade Type
title: "Momentum em FX"
description: "Comprar as moedas que mais subiram em 1 mês (ajustado por vol); em 3 anos há reversão."
tags: [momentum, tecnica, cta]
x-wiki-asset-class: [emfx]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Momentum em FX

**O que é:** ranquear as moedas pelo retorno passado ajustado por vol e **comprar as vencedoras** (long-only) ou **comprar as vencedoras e vender as perdedoras** (long-short). Veja [momentum](../conceitos/momentum.md).

## Parâmetros do livro
- Janela de **1 mês** (às vezes 3). Ajuste por vol **no sinal e no peso**. Long-only com IR de ~0,86.
- Combine o long-only com o long-short (têm correlação negativa nos drawdowns) e acrescente reversão de 3 anos e breadth.

## Regras que usam este trade

<!-- regras:auto -->
* [Técnicos: momentum de 1 mês, reversão em 3 anos e breadth](../regras/emfx/tecnicos-momentum-reversao-breadth.md) - Momentum de curto prazo ajustado por vol funciona (IR ~0,86); em 3 anos prevalece a reversão à média; breadth (dias de alta menos dias de baixa) mantém você do lado certo.
<!-- /regras:auto -->
