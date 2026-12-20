---
type: Concept
title: "Gregas: delta, gamma, theta, vega, rho, vanna e volga"
description: "As sensibilidades do preço da opção. Delta e gamma medem o risco de preço, theta o tempo, vega a vol implícita; vanna e volga medem como o vega muda e explicam o custo do smile."
tags: [gregas, delta, gamma, theta, vega, rho, vanna, volga]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
  - id: wystup2006
    resource: ../fontes/wystup-2006-fx-options-structured-products.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Gregas

| Grega | Mede | Leitura prática | Sinal (comprado em call/put) |
|---|---|---|---|
| **Delta** | ΔV / ΔS | posição equivalente no ativo; também aproxima a probabilidade de terminar no dinheiro | call +, put − |
| **Gamma** | Δdelta / ΔS | quanto o delta muda; risco de movimento **grande** | + |
| **Theta** | ΔV / Δtempo | custo (ou ganho) diário da passagem do tempo | − em geral |
| **Vega** | ΔV / Δvol implícita | exposição ao nível da vol implícita | + |
| **Rho** | ΔV / Δjuro | sensibilidade ao juro (em FX, há rho doméstico e estrangeiro) | call +, put − |
| **Vanna** | Δvega / ΔS = Δdelta / Δvol | como o vega muda com o spot; ligado ao **risk reversal** | depende do strike |
| **Volga (vomma)** | Δvega / Δvol | convexidade em vol; ligado ao **butterfly** | + fora do dinheiro |

## Relações que o trader usa (Natenberg, caps. 7–9)
- **Gamma e theta andam juntos com sinais opostos:** quem está comprado em gamma paga theta, e vice-versa. Não existe convexidade de graça. Veja [hedge dinâmico](hedge-dinamico.md).
- **O gamma ATM explode perto do vencimento.** O vega ATM cresce com `√T`: opções longas têm mais vega, opções curtas, mais gamma.
- **Gregas mudam:** a delta de hoje não é a de amanhã. Gamma, vanna e "charm" (Δdelta/Δtempo) descrevem essa mudança.
- **Gregas de carteira se somam**, exceto o vega entre vencimentos diferentes. Veja [estrutura a termo](estrutura-a-termo-vol.md).

## Vanna e volga
Wystup chama a atenção para essas duas: um book vega-neutro ainda perde dinheiro se o spot ou a vol andarem, porque o vega muda. Vanna e volga são a base do método [vanna-volga](../modelos/vanna-volga.md), que precifica o custo de hedgear o smile com risk reversals e butterflies.[^wystup2006]

## Fórmulas (Black-Scholes generalizado, `q` = dividendo ou juro estrangeiro)
- Delta: `cp·e^(−qT)·N(cp·d₁)`
- Gamma: `e^(−qT)·n(d₁) / (S·σ·√T)`
- Vega: `S·e^(−qT)·n(d₁)·√T`
- Vanna: `−e^(−qT)·n(d₁)·d₂ / σ`
- Volga: `vega·d₁·d₂ / σ`

## Implementação
```python
from opcoes import bs_greeks
g = bs_greeks(S=100, K=105, T=1, r=0.05, q=0.02, sigma=0.2, cp=1)
g.delta, g.gamma, g.vega / 100, g.theta / 365, g.vanna, g.volga
```
O vega vem por 1,00 de vol (divida por 100 para "por ponto"), e o theta, por ano (divida por 365 para "por dia"). Os testes comparam cada grega com diferenças finitas. Código em [`opcoes.py`](../codigo/opcoes.py).

[^natenberg2015]: Natenberg (2015), caps. 7 e 9.
[^wystup2006]: Wystup (2006), seções 1.2.3 e 3.1.
