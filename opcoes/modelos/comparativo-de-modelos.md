---
type: Concept
title: "Comparativo de modelos de opções: o que cada um acerta e erra"
description: "Black-Scholes, binomial, vanna-volga, SABR, volatilidade local, Heston e LSV comparados em calibração, dinâmica do smile, custo computacional e uso típico."
tags: [modelos, comparativo, trade-offs, black-scholes, vol-local, heston, sabr, lsv, vanna-volga]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
  - id: clark2011
    resource: ../fontes/clark-2011-fx-option-pricing.md
  - id: wystup2006
    resource: ../fontes/wystup-2006-fx-options-structured-products.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Comparativo de modelos de opções

**A pergunta certa** não é "qual modelo é verdadeiro", mas "qual erra menos **para este produto**". Um modelo bom para vanillas pode errar feio em barreiras, e vice-versa.

## Tabela de trade-offs

| Modelo | Fita o smile de hoje? | Dinâmica do smile | Smile forward | Custo | Uso típico | Página |
|---|---|---|---|---|---|---|
| **Black-Scholes / GK / Black-76** | não (1 vol por opção) | — | plano | fórmula fechada | cotação (a vol implícita é a "língua" do mercado), gregas, vanillas | [Black-Scholes](black-scholes.md) |
| **Binomial (CRR)** | não | — | plano | árvore O(n²) | americanas, ensino | [Binomial](binomial.md) |
| **Vanna-volga** | sim, com 3 pilares por prazo | implícita, via regra de bolso | — | quase fechado | interpolar o smile de FX; regra de bolso para exóticos de 1ª geração | [Vanna-volga](vanna-volga.md) |
| **SABR** | sim, um prazo por vez (4 parâmetros) | o smile anda com o forward (backbone controlado por β) | aproximado | fórmula assintótica | swaptions e caps; smile de FX e juros por prazo | [SABR](sabr.md) |
| **Vol local (Dupire)** | **sim, exatamente** (toda a superfície) | sticky strike aproximado: o smile **não** anda com o spot | **achata demais** | PDE ou MC 1D | exóticos que dependem de distribuições terminais; base do LSV | [Vol local](volatilidade-local.md) |
| **Heston** | aproximadamente (5 parâmetros, com dificuldade nas asas curtas) | sticky delta: o smile anda com o spot | realista | Fourier semi-fechado; PDE 2D | forward smile, cliquets, vol de vol | [Heston](heston.md) |
| **LSV** (local-estocástica) | **sim** (pela parte local) | ajustável entre sticky strike e sticky delta (pelo "mix") | ajustável | PDE 2D ou MC + calibração pesada | **padrão da indústria** para barreiras e touch em FX | [LSV](lsv.md) |
| Saltos (Merton, Bates) | melhora as asas curtas | — | — | PIDE (mais cara) | prazos muito curtos, eventos | — |

## Os grandes trade-offs
1. **Ajuste estático contra dinâmica.** A vol local fita tudo hoje, mas prevê uma dinâmica de smile errada: subestima o smile forward, segundo Clark. A vol estocástica tem dinâmica melhor, mas não fita tudo. O LSV mistura os dois.[^clark2011]
2. **Calibração contra estabilidade.** Mais parâmetros fitam melhor e ficam mais instáveis dia a dia, o que gera hedges que oscilam. Clark insiste que um modelo difícil de calibrar tem pouca utilidade prática.[^clark2011]
3. **Velocidade contra generalidade.** Fórmula fechada < Fourier < árvore/PDE 1D < PDE 2D < Monte Carlo. Veja [métodos numéricos](metodos-numericos.md).
4. **Modelo contra regra de bolso.** Antes do LSV, as mesas usavam [vanna-volga](vanna-volga.md) com ajustes ad hoc. É rápido e intuitivo, mas Wystup avisa que exige muito cuidado e acumula exceções.[^wystup2006]

## O que todos assumem (e o mundo viola) — Natenberg, cap. 23
| Hipótese | Realidade | Remendo |
|---|---|---|
| Mercado sem atrito | custos, spread bid/ask, margens | margem de erro, ajuste menos frequente |
| Juro constante | juros mudam | rho, curvas |
| Vol constante | vol muda e reverte à média | vol estocástica, estrutura a termo |
| Negociação contínua | gaps, fins de semana | saltos, vol de eventos |
| Vol independente do preço | skew | CEV, vol local, SV correlacionada |
| Retornos lognormais | caudas gordas, assimetria | smile, modelos de saltos |

## Como escolher (resumo prático)
- **Vanilla europeia líquida:** Black-Scholes com a vol do smile, interpolada por vanna-volga ou SABR.
- **Americana:** binomial ou PDE, com a vol do smile.
- **Barreira ou touch em FX:** LSV calibrado às vanillas e com o "mix" calibrado a preços de one-touch e double-no-touch. Veja [Barreiras dependem do mix](../regras/risco-de-modelo/barreiras-dependem-do-mix-lv-sv.md).
- **Produtos de vol forward (cliquets, forward starts):** um modelo com vol estocástica. Nunca vol local pura. Veja [regra](../regras/risco-de-modelo/vol-local-nao-serve-para-smile-forward.md).

[^natenberg2015]: Natenberg (2015), cap. 23.
[^clark2011]: Clark (2011), caps. 5, 6 e 8.
[^wystup2006]: Wystup (2006), seção 3.1.
