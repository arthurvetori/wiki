---
type: Trading Rule
title: "Alocação sem Markowitz: 50-50 entre externa e local; risk parity em EMFX"
description: "Entre EMBI e GBI-EM, uma mistura 50-50 supera o risk parity. Numa carteira EMFX, risk parity (IR 1,31), HRP (1,23) e pesos iguais (1,14) superam o índice de moedas do GBI-EM (0,61)."
tags: [risk-parity, hrp, markowitz, alocacao, overlay-fx]
x-wiki-asset-class: [emfx, em-credit, em-local]
x-wiki-trade-types: [alocacao]
x-wiki-book-section: "10.3"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 10.3"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Alocação sem Markowitz

> **Regra:**
> - **Esqueça média-variância e Black-Litterman** (previsões de retorno não são confiáveis e geram soluções de canto).
> - **Entre dívida local e externa:** uma **mistura 50-50** supera o risk parity (pesos pela vol de 3 meses). Para escolher o overweight, use a [regra externa contra local](../em-credit/externa-vs-local.md).
> - **Overlay de EMFX:** use **risk parity** (vol igual, janela de 3 meses), **HRP** ou **pesos iguais**, com um universo de moedas **maior** que o do índice.

## Evidência (EMFX)
| Método | IR |
|---|---|
| Risk parity | **1,31** |
| HRP (hierarchical risk parity) | 1,23 |
| Pesos iguais | 1,14 |
| Índice de moedas do GBI-EM | 0,61 |

- O HRP tem o maior **retorno**. Os pesos do GBI-EM vêm do mercado de bonds, não do de moedas. Diversificar mais ajuda.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Construção de carteira e alocação](../../trades/alocacao.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 10.3.
