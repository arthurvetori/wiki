---
type: Source
title: "Foreign Exchange Option Pricing: A Practitioner's Guide (Clark, 2011)"
description: "Guia quantitativo de opções de câmbio: convenções de delta e ATM, construção da superfície de vol, volatilidade local, estocástica e LSV, métodos numéricos e exóticos."
resource: urn:isbn:9780470683682
tags: [livro, opcoes, fx, volatilidade-local, heston, sabr, lsv, metodos-numericos]
author: [Iain J. Clark]
publisher: John Wiley & Sons
year: 2011
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Foreign Exchange Option Pricing (Clark, 2011)

**Ideia central:** a visão do quant de uma mesa de FX. Explica como o mercado cota (deltas, ATM, strangle de mercado), como construir uma superfície de volatilidade sem arbitragem e quais modelos usar para exóticos, com os **trade-offs** de calibração e cálculo.

> A wiki resume e reescreve as ideias do livro com outras palavras, para estudo. Ela não substitui o livro.

## Capítulos e onde aparecem na wiki

| Cap. | Tema | Páginas |
|---|---|---|
| 1 | Mercado de FX: cotação, liquidação, cutoffs | [Convenções de FX](../conceitos/convencoes-fx.md) |
| 2 | Neutralidade ao risco, Garman-Kohlhagen, Fourier | [Black-Scholes](../modelos/black-scholes.md), [Heston](../modelos/heston.md) |
| 3 | As várias convenções de delta, ATM, strangle de mercado | [Convenções de FX](../conceitos/convencoes-fx.md), [regra](../regras/fx/confira-convencao-antes-de-cotar.md) |
| 4 | Construção da superfície e interpolação temporal | [Estrutura a termo](../conceitos/estrutura-a-termo-vol.md), [smile](../conceitos/smile-e-skew.md) |
| 5 | Volatilidade local (Dupire), CEV | [Volatilidade local](../modelos/volatilidade-local.md) |
| 6 | Vol incerta, Heston, SABR, LSV | [Heston](../modelos/heston.md), [SABR](../modelos/sabr.md), [LSV](../modelos/lsv.md) |
| 7 | Monte Carlo, PDEs, calibração | [Métodos numéricos](../modelos/metodos-numericos.md) |
| 8 | Barreiras, binárias, sensibilidade ao modelo | [Barreiras e touch](../trades/barreiras-e-touch.md), [regra](../regras/risco-de-modelo/barreiras-dependem-do-mix-lv-sv.md) |
| 9 | Exóticos de 2ª geração, variance swaps | [Variance swap](../trades/variance-swap.md) |
| 10–11 | Multimoedas e longo prazo | ainda não coberto |
