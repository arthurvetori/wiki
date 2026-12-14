---
type: Trade Type
title: "Alocação regional (overweight/underweight)"
description: "Mudar o peso entre regiões (CEEMEA, Latam, Ásia) contra o benchmark conforme a visão sobre EUR e commodities."
tags: [alocacao, regioes, benchmark]
x-wiki-asset-class: [emfx, em-credit]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Alocação regional (overweight/underweight)

**O que é:** para investidores com benchmark, aumentar o peso de uma região e reduzir o de outra.

## Regras do livro
- **EUR forte:** overweight em CEEMEA, underweight na Ásia.
- **Commodities fortes:** overweight na Latam, underweight na Ásia.

## Regras que usam este trade

<!-- regras:auto -->
* [Otimista com EUR: overweight CEEMEA contra Ásia](../regras/macro-global/eur-forte-ceemea-vs-asia.md) - Nenhuma moeda EM tem beta negativo ao EUR; CEEMEA tem os maiores betas e a Ásia os menores.
* [Otimista com commodities: overweight Latam contra Ásia](../regras/macro-global/commodities-latam-vs-asia.md) - A Latam produz e a Ásia consome commodities; petróleo mais caro valoriza quase todas as moedas EM, inclusive as de importadores.
<!-- /regras:auto -->
