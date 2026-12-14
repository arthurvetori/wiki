---
type: Trade Type
title: "Dívida externa contra local"
description: "Escolher entre a dívida em USD (EMBI) e a dívida local (GBI-EM, com ou sem hedge) conforme o USD, o US HY e o juro real."
tags: [embi, gbi-em, hedge-cambial]
x-wiki-asset-class: [em-credit, em-rates]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Dívida externa contra local

**O que é:** decidir entre **dívida externa** (em USD, risco de crédito) e **dívida local** (em moeda local, risco de juros e de câmbio).
- Sem hedge: o **USD** decide. Com hedge: o **US HY** decide (crédito EM ≈ 1,2 × juros locais com hedge + US HY).

## Regras que usam este trade

<!-- regras:auto -->
* [Dívida externa ou local: USD, US HY e diferencial de juro real](../regras/em-credit/externa-vs-local.md) - Sem hedge, dívida local supera quando o USD enfraquece. Contra juros locais com hedge, prefira dívida externa se estiver otimista com US HY. O diferencial de juro real entre local e externo volta à média.
<!-- /regras:auto -->
