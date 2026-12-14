---
type: Trade Type
title: "Steepener (aposta na inclinação da curva)"
description: "Recebe a ponta curta e paga a longa (neutro em DV01); ganha quando a curva inclina. É o receiver para medrosos nos ciclos de corte."
tags: [curva, 2s10s, 2s5s, dv01]
x-wiki-asset-class: [em-rates]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Steepener (aposta na inclinação da curva)

**O que é:** **recebe a ponta curta** (por exemplo, 2 anos) e **paga a longa** (por exemplo, 10 anos), em proporção **neutra em DV01**. Ganha quando a curva **inclina** (o spread 2s10s aumenta).

## Quando usar (segundo o livro)
- 2s10s (2s5s no Brasil): começa alguns meses **antes do primeiro corte**.
- 1s2s: **depois do último corte** (o swap de 1 ano rola rápido, então é preciso rebalancear).
- Depois de **desastres naturais** (2s5s, cerca de 10 bp em 40 dias).
- Melhor combinação: ciclo local de corte e UST se desvalorizando.

## Vantagens sobre o receiver
- Sharpe maior e carry menos negativo. Em EM, a aversão a risco **inclina** a curva, o que protege a posição.

## Riscos
- Uma alta de emergência **achata** a curva com força. Bear flattening.

## Regras que usam este trade

<!-- regras:auto -->
* [Derivativos: armas de alfa em massa](../regras/portfolio/derivativos-alfa.md) - Use swaps (IRS, ND-IRS), CDS e total return swaps para operar a ponta curta, a curva e os spreads de asset swap, separar a visão de juros da de câmbio e reduzir impostos e custos.
* [Desastres naturais: receba no curto prazo e pague o rali](../regras/em-rates-eventos/desastres-naturais.md) - Depois de um desastre de mais de 1% do PIB, o swap de 2 anos cai (receiver curto, ~20 dias) e depois volta; a curva abre (2s5s, ~10 bp em 40 dias).
* [Steepeners são receivers para medrosos; flatteners são payers para medrosos](../regras/em-rates/steepeners-e-flatteners.md) - O 2s10s abre (steepening) a partir de alguns meses antes do primeiro corte e fecha (flattening) indo para o primeiro hike; o 1s2s faz o contrário. Investidores limitados por caixa devem usar a ponta longa.
<!-- /regras:auto -->
