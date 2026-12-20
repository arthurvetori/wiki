---
type: Concept
title: "Duration, DV01 e convexidade"
description: "Duration mede a sensibilidade do preço a um choque pequeno e paralelo da curva; a convexidade corrige para choques grandes. Juntas definem o hedge de primeira e segunda ordem."
tags: [duration, dv01, convexidade, hedge, imunizacao]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Duration, DV01 e convexidade

## Os cinco teoremas do preço de títulos (cap. 5)
Preço e yield andam em sentidos opostos. A sensibilidade é **maior** para prazos **longos** e cupons **baixos**. A relação é convexa: uma queda de yield aumenta o preço mais do que uma alta igual o reduz.[^martellini2003]

## Riscos de taxa
- **Risco de reinvestimento:** os cupons serão reinvestidos a taxas desconhecidas (ruim se as taxas caem).
- **Risco de ganho de capital:** o preço de venda antes do vencimento é desconhecido (ruim se as taxas sobem).
- A **duration de Macaulay** é o horizonte em que os dois se compensam para choques pequenos. É a base da **imunização**.

## As três durations
| Medida | Fórmula | Uso |
|---|---|---|
| **Macaulay** | média dos prazos ponderada pelo valor presente dos fluxos | horizonte de imunização; num zero-cupom, é igual ao prazo |
| **Modificada** | Macaulay / (1 + y/m) | variação **percentual**: `ΔP/P ≈ −D_mod·Δy` |
| **$duration** (DV01 = $duration × 1 bp) | D_mod × P | variação **absoluta**; base do hedge. Veja [DV01](../../macro-trading/conceitos/dv01.md) |

## Convexidade (cap. 6)
`ΔP/P ≈ −D_mod·Δy + ½·C·Δy²`
- A convexidade mede como a $duration muda com a yield. É **positiva** em títulos sem opção e ajuda nas duas direções.
- Com choques grandes, a aproximação só por duration erra muito. Com convexidade, o erro cai bastante: os testes mostram mais de 5× menos erro num choque de 200 bp.
- **Barbell é mais convexo que bullet** de mesma duration, porque a convexidade cresce mais que linearmente com o prazo. Veja [barbell e bullet](../trades/barbell-e-bullet.md).
- Títulos com opção (callables, MBS) podem ter **convexidade negativa**. Veja [opções embutidas](opcoes-embutidas-e-oas.md).

## Hedge
- **1ª ordem:** a quantidade do instrumento de hedge é `q = −$Dur_carteira / $Dur_hedge`.
- **2ª ordem:** com dois instrumentos, zere a $duration e a $convexidade ao mesmo tempo.
- **Limite:** só vale para choques **pequenos** e **paralelos**. Veja [Duration só serve para choques pequenos e paralelos](../regras/risco/duration-so-para-choques-pequenos-e-paralelos.md) e [hedge por fatores](hedge-por-fatores.md).

## Implementação
```python
from renda_fixa import bond_risk, duration_hedge_ratio, price_change_approx
r = bond_risk(coupon=0.05, maturity=10, y=0.045, freq=2)   # macaulay, modified, dollar_duration, dv01, convexity
```
Os testes comparam a $duration e a convexidade com diferenças finitas. Código em [`renda_fixa.py`](../codigo/renda_fixa.py).

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), caps. 5 e 6.
