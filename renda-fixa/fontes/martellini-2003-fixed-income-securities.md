---
type: Source
title: "Fixed-Income Securities: Valuation, Risk Management and Portfolio Strategies (Martellini, Priaulet & Priaulet, 2003)"
description: "Manual completo de renda fixa: preços e taxas, curva zero, duration e hedge por fatores, gestão passiva e ativa, swaps, futuros, modelos de juros e de crédito, opções de juros e securitização."
resource: urn:isbn:0470852771
tags: [livro, renda-fixa, curva-de-juros, duration, modelos-de-juros, credito, derivativos]
author: [Lionel Martellini, Philippe Priaulet, Stéphanie Priaulet]
publisher: John Wiley & Sons (Wiley Finance)
year: 2003
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Fixed-Income Securities (Martellini, Priaulet & Priaulet, 2003)

**Ideia central:** um manual que vai do básico (preço e yield) à gestão de carteiras e aos modelos de apreçamento de derivativos de juros e de crédito, sempre com exemplos numéricos e foco em **risco e estratégia**. Os autores combinam visão acadêmica (EDHEC) e de mercado (HSBC-CCF).

> A wiki resume e reescreve as ideias do livro com outras palavras, para estudo. Ela não substitui o livro. Os exemplos numéricos do livro são ilustrativos, e o mercado descrito é o de 2001–2002 (era Libor, antes dos juros negativos).

## Capítulos e onde aparecem na wiki

| Parte | Cap. | Tema | Páginas |
|---|---|---|---|
| I | 1–2 | Títulos, mercado monetário, preços e taxas | [Preços e taxas](../conceitos/precos-e-taxas.md) |
| II | 3 | Fatos empíricos e teorias da estrutura a termo | [Estrutura a termo](../conceitos/estrutura-a-termo.md) |
| II | 4 | Curva zero e curvas de spread de crédito | [Curva zero](../conceitos/curva-zero.md), [regra](../regras/risco/prefira-metodos-indiretos-de-curva.md) |
| III | 5 | Duration | [Duration e convexidade](../conceitos/duration-e-convexidade.md) |
| III | 6 | Além da duration: convexidade, PCA, Nelson-Siegel | [Hedge por fatores](../conceitos/hedge-por-fatores.md), [regra](../regras/risco/duration-so-para-choques-pequenos-e-paralelos.md) |
| IV | 7 | Gestão passiva (indexação) | [Gestão passiva](../conceitos/gestao-passiva.md) |
| IV | 8 | Gestão ativa: timing e ineficiências | [Regras de gestão ativa](../regras/gestao-ativa/index.md), [trades](../trades/index.md) |
| IV | 9 | Medida de performance | [Gestão passiva](../conceitos/gestao-passiva.md) |
| V | 10 | Swaps | [Swaps](../conceitos/swaps.md) |
| V | 11 | Forwards e futuros, CTD | [Futuros e CTD](../conceitos/futuros-e-ctd.md) |
| VI | 12 | Modelos da dinâmica da curva | [Comparativo de modelos de juros](../modelos/comparativo-de-modelos-de-juros.md) |
| VI | 13 | Modelos de spread de crédito | [Modelos de crédito](../modelos/modelos-de-credito.md) |
| VII | 14 | Callables, putables, conversíveis, opções sobre títulos | [Opções embutidas e OAS](../conceitos/opcoes-embutidas-e-oas.md) |
| VII | 15 | Opções sobre futuros, caps, floors, swaptions | [Black-76](../modelos/black-76-caps-swaptions.md) |
| VII | 16 | Exóticos de juros e derivativos de crédito | [Derivativos de crédito](../trades/derivativos-de-credito.md) |
| VIII | 17–18 | MBS e ABS | [MBS e ABS](../conceitos/mbs-e-abs.md) |

**Implementações:** [`renda_fixa.py`](../codigo/renda_fixa.py), com testes em [`test_renda_fixa.py`](../codigo/test_renda_fixa.py).
