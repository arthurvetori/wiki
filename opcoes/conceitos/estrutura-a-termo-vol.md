---
type: Concept
title: "Estrutura a termo da volatilidade e vol forward"
description: "Vols implícitas de prazos diferentes andam em ritmos diferentes: o curto oscila mais, o longo fica perto da média. A vol forward isola o trecho entre dois vencimentos e revela meses caros ou baratos."
tags: [volatilidade, estrutura-a-termo, vol-forward, calendario, vega]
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

# Estrutura a termo da volatilidade e vol forward

**Definição:** a curva de vols implícitas ATM por vencimento. Por causa da reversão à média, ela costuma ser **negativamente inclinada** quando a vol está alta (o mercado espera que a vol caia) e **positivamente inclinada** quando a vol está baixa.[^natenberg2015]

**Exceções:**
- O **mês da frente** muitas vezes se descola do resto da curva (eventos, vencimento próximo). Muitos traders o tratam separado.
- Em commodities há **sazonalidade**. Natenberg mostra opções de gás natural de outubro sempre mais caras por causa da temporada de furacões.

## Vega não se soma entre vencimentos
Como o curto mexe mais que o longo, uma carteira com vega total zero pode estar, na prática, vendida em vol. Natenberg sugere expressar todos os vegas em "pontos do mês de referência", multiplicando cada vega pela sensibilidade daquele mês ao mês de referência.[^natenberg2015] Veja [Pondere o vega pela estrutura a termo](../regras/volatilidade/pondere-vega-pela-estrutura.md).

## Vol forward (aditividade da variância)
A variância total `σ²T` se soma no tempo. A vol entre os vencimentos `t₁` e `t₂` é:

`σ_fwd(t₁,t₂) = √[(σ₂² t₂ − σ₁² t₁) / (t₂ − t₁)]`

- Se o radicando for **negativo**, a curva tem **arbitragem de calendário**: a variância total precisa ser crescente no prazo.
- Clark usa a mesma ideia para interpolar a superfície no tempo ("flat forward vol"), e a ligação com a vol **instantânea** do modelo: `σ_impl(T)² = (1/T)∫σ(t)² dt`.[^clark2011]

## A vol implícita do calendar spread
Natenberg propõe achar a **vol única** que faz o calendar spread (comprar um mês, vender outro) valer o preço de mercado. Plotada sobre a curva, ela funciona como "lupa": mostra quais meses estão caros ou baratos em relação aos vizinhos. Isso abre trades de [calendar](../trades/calendar.md) e de "time butterfly".[^natenberg2015]

## Implementação
```python
from opcoes import forward_vol
forward_vol(0.20, 1.0, 0.25, 2.0)   # vol entre 1 e 2 anos ≈ 29,2%
```
A função levanta erro quando há arbitragem de calendário. Código em [`opcoes.py`](../codigo/opcoes.py).

[^natenberg2015]: Natenberg (2015), cap. 20, "The Term Structure of Implied Volatility" e "Forward Volatility".
[^clark2011]: Clark (2011), caps. 4 e 5.
