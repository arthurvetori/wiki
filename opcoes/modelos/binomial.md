---
type: Concept
title: "Árvore binomial (Cox-Ross-Rubinstein)"
description: "Discretiza o preço em sobe/desce com probabilidade neutra ao risco e resolve de trás para frente. Converge para o Black-Scholes e é o jeito mais simples de precificar americanas."
tags: [modelos, binomial, crr, americanas, arvore]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
  - id: classicos
    resource: ../fontes/artigos-classicos-de-modelos.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Árvore binomial (CRR)

**Construção (Natenberg, cap. 19):**
- Em cada passo `Δt`, o preço sobe para `S·u` ou cai para `S·d`, com `u = e^(σ√Δt)` e `d = 1/u`.
- Probabilidade **neutra ao risco**: `p = (e^((r−q)Δt) − d) / (u − d)`. Não é a probabilidade real; é a que faz o ativo render o juro sem risco.
- No vencimento, o valor é o payoff. Voltando nó a nó: `V = e^(−rΔt)[p·V_up + (1−p)·V_down]`.
- **Americana:** em cada nó, `V = max(continuar, exercer agora)`.

## Trade-offs
| Prós | Contras |
|---|---|
| intuitivo; mostra a lógica da neutralidade ao risco | convergência oscilante (o erro "serrilha" com n par/ímpar) |
| americanas e dividendos discretos com facilidade | custo O(n²); fica lento para muitos passos ou ativos |
| gregas direto da árvore (delta e gamma pelos nós iniciais) | vol constante; para smile, precisa de árvores implícitas (Derman-Kani) |

**Melhorias comuns:** média de n e n+1 passos, Leisen-Reimer, árvores trinomiais e extrapolação de Richardson.

## Implementação
```python
from opcoes import crr_price
crr_price(S=100, K=100, T=1, r=0.05, q=0, sigma=0.2, cp=-1, steps=1000, american=True)
```
O código é vetorizado com numpy. Os testes mostram convergência para o Black-Scholes (erro < 0,01 com 1000 passos) e prêmio positivo do exercício antecipado na put. Código em [`opcoes.py`](../codigo/opcoes.py).

[^natenberg2015]: Natenberg (2015), cap. 19.
