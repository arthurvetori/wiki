---
type: Concept
title: "Árvore binomial de juros calibrada à curva (Ho-Lee, BDT, Hull-White)"
description: "Uma árvore de taxa curta cujos parâmetros por passo são escolhidos para reproduzir a curva zero de hoje. É a ferramenta padrão para callables, putables e OAS."
tags: [modelos, arvore, ho-lee, bdt, hull-white, calibracao, arrow-debreu]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Árvore binomial de juros

**Construção (cap. 12.1 e 12.3):**
1. Divida o tempo em passos `Δt`. Em cada nó, a taxa curta sobe ou desce com probabilidade ½.
2. **Calibre** um parâmetro por passo (`θᵢ`) para que a árvore reprecifique o zero-cupom de mercado daquele prazo. Os **preços de Arrow-Debreu** (o valor hoje de receber 1 num nó) permitem fazer isso passo a passo, por indução para frente.
3. Precifique de trás para frente: `V = e^(−rΔt)·½(V_up + V_down)`, aplicando as regras de exercício em cada nó.[^martellini2003]

## Variantes
| Árvore | Taxa em cada nó | Característica |
|---|---|---|
| **Ho-Lee** | `θᵢ + σ√Δt·(2j − i)` (aditiva) | simples; permite taxas negativas; sem reversão à média |
| **Black-Derman-Toy** | lognormal | taxas positivas; vol pode depender do prazo |
| **Hull-White** (trinomial, apêndice do cap. 12) | aditiva com reversão à média | ramificação ajustada nas pontas; o padrão de mercado para um fator |

## Trade-offs
| Prós | Contras |
|---|---|
| reprecifica a curva por construção | um fator: não capta mudanças de forma da curva |
| americanas e Bermudas naturalmente | a vol precisa ser calibrada a opções (caps, swaptions) |
| base do OAS e da duration efetiva | árvores não servem para dependência de caminho (MBS): use Monte Carlo |

## Implementação
```python
from renda_fixa import HoLeeTree
tree = HoLeeTree(zero_func=lambda t: 0.03 + 0.003*t, T=5, steps=50, sigma=0.01)
tree.price_bond(0.05)                                                   # = preço pela curva
tree.price_bond(0.06, call_price=100.0, first_call_step=20)             # callable
```
O teste confirma que um título sem opção precificado na árvore bate com o preço pela curva (erro < 1e-8). Veja o uso em [opções embutidas e OAS](../conceitos/opcoes-embutidas-e-oas.md). Código em [`renda_fixa.py`](../codigo/renda_fixa.py).

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), caps. 12 e 14 e apêndice 12.7.
