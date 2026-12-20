---
type: Concept
title: "Modelos de crédito: estruturais (Merton) e de forma reduzida (intensidade)"
description: "Estruturais tratam a ação como uma call sobre os ativos e o default como ativos abaixo da dívida; de forma reduzida, o default é um evento com intensidade calibrada aos spreads. Interpretação contra tratabilidade."
tags: [modelos, credito, merton, forma-reduzida, intensidade, default]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Modelos de crédito

## Estruturais (cap. 13.2.1–13.2.2)
**Merton (1974):** os ativos da empresa seguem um processo lognormal. A dívida é um zero-cupom de face `D`.
- **Ação = call** sobre os ativos com strike `D`.
- **Dívida = dívida sem risco − put** sobre os ativos.
- Default se os ativos ficarem abaixo de `D` no vencimento.

Os **modelos posteriores** acrescentam default antes do vencimento (barreira: Black-Cox, Longstaff-Schwartz), juros estocásticos e estrutura de capital mais realista.[^martellini2003]

## Forma reduzida (cap. 13.2.3)
O default é um evento surpresa com **intensidade** λ (taxa de chegada). Com recuperação de valor de mercado: `spread ≈ λ·(1 − R)`. A intensidade é calibrada aos preços de títulos ou CDS e encaixa-se nos modelos de curva já vistos (basta descontar a `r + λ(1−R)`).

## Trade-offs
| | Estrutural | Forma reduzida |
|---|---|---|
| Interpretação | **alta**: liga o default à alavancagem e à vol dos ativos | baixa: o default é exógeno |
| Calibração | difícil (ativos e vol não observados) | direta aos spreads |
| Spreads curtos | tende a dar spreads **perto de zero** em prazos curtos (sem saltos), o que não bate com o mercado | fita qualquer curva de spread |
| Uso | análise de capital, ligação ação-crédito, sinais de deterioração | apreçamento e hedge de derivativos de crédito |

## Probabilidade histórica contra neutra ao risco (cap. 13.2.4)
As probabilidades implícitas nos spreads são muito maiores que as históricas: o risco de default é remunerado. Veja [spread de crédito](../conceitos/spread-de-credito.md) e a regra [O spread paga bem mais que a perda esperada](../regras/credito/spread-paga-mais-que-a-perda-esperada.md).

## Implementação
```python
from renda_fixa import merton, implied_default_prob, risky_zcb
merton(V0=100, D=70, T=5, r=0.03, sigma_v=0.25)        # equity, debt, spread, pd_rn
implied_default_prob(spread=0.005, recovery=0.10)      # ~0,56% ao ano (exemplo do livro)
```
Os testes verificam que equity + dívida = ativos, que o spread e a PD sobem com a alavancagem e o exemplo numérico do livro. Código em [`renda_fixa.py`](../codigo/renda_fixa.py).

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), cap. 13.
