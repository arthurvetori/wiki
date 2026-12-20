---
type: Trade Type
title: "Barreiras, digitais e touch"
description: "Opções que nascem ou morrem quando o spot toca um nível (knock-in, knock-out) e apostas binárias (one-touch, no-touch, double-no-touch). Muito sensíveis ao modelo de smile."
tags: [barreiras, one-touch, double-no-touch, digitais, exoticos, fx]
x-wiki-asset-class: [opcoes-fx]
sources:
  - id: wystup2006
    resource: ../fontes/wystup-2006-fx-options-structured-products.md
  - id: clark2011
    resource: ../fontes/clark-2011-fx-option-pricing.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Barreiras, digitais e touch

**Tipos (Wystup 1.5; Clark 8):**
- **Knock-out / knock-in:** uma vanilla que deixa de existir ou passa a existir ao tocar a barreira. Valem a relação KO + KI = vanilla.
- **Digital europeia:** paga um valor fixo se terminar acima (ou abaixo) do strike. É o limite de um call spread muito estreito.
- **One-touch / no-touch:** paga se tocar (ou não tocar) a barreira até o vencimento. **Double-no-touch (DNT):** paga se ficar entre duas barreiras.

**Por que são difíceis:**
- **Dependem do caminho** e do smile **forward**, não só do smile de hoje. Os preços de mercado se desviam sistematicamente do Black-Scholes. O "gráfico do bigode" de Clark mostra one-touches baratos (valor teórico ~10%) negociados acima do teórico e os de ~50% abaixo, um sinal de distribuição com caudas gordas.[^clark2011]
- **Gamma e vega explodem** perto da barreira e do vencimento. O hedge fica difícil (barrier bending, Clark 8.6).
- **Modelo:** use [LSV](../modelos/lsv.md) calibrado. A regra de bolso [vanna-volga](../modelos/vanna-volga.md), com o fator de probabilidade de não tocar, serve de checagem.

Veja [Barreiras dependem do mix entre vol local e estocástica](../regras/risco-de-modelo/barreiras-dependem-do-mix-lv-sv.md).


## Regras que usam este trade

<!-- regras:auto -->
* [Barreiras dependem do mix entre vol local e estocástica](../regras/risco-de-modelo/barreiras-dependem-do-mix-lv-sv.md) - Modelos que fitam as mesmas vanillas dão preços muito diferentes para one-touches e double-no-touches. Calibre o mix do LSV a exóticos líquidos; os DNTs de ~10% são os mais sensíveis.
* [Escolha explicitamente a dinâmica do smile (sticky strike, delta ou mista)](../regras/skew/escolha-a-dinamica-do-smile.md) - Risco, P&L explicado e hedge dependem de como o smile se move com o spot. Defina a hipótese, meça-a nos dados e use um modelo coerente com ela.
* [Não use vol local pura para produtos que dependem do smile forward](../regras/risco-de-modelo/vol-local-nao-serve-para-smile-forward.md) - A vol local fita as vanillas de hoje, mas prevê um smile futuro achatado demais. Forward starts, cliquets e opções compostas ficam mal precificados; use vol estocástica ou LSV.
* [Use o vanna-volga como regra de bolso, não como modelo](../regras/risco-de-modelo/vanna-volga-com-cuidado.md) - O vanna-volga ajusta o preço Black-Scholes pelo custo de hedgear vanna e volga com RR e BF. É rápido e intuitivo, mas assume que o RR não tem volga e o BF não tem vanna, e precisa de ajustes por produto.
<!-- /regras:auto -->

[^clark2011]: Clark (2011), seções 8.5 e 8.6.
