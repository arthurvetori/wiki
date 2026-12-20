---
type: Concept
title: "Futuros de juros, fator de conversão e cheapest-to-deliver"
description: "Futuros de títulos têm um título nocional; o vendedor entrega qualquer título elegível ajustado por um fator de conversão imperfeito e por isso escolhe o mais barato (CTD). O repo implícito identifica o CTD."
tags: [futuros, ctd, fator-de-conversao, repo-implicito, basis, cash-and-carry]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Futuros de juros e CTD

## Forward contra futuro
Forwards são de balcão e não têm fluxos intermediários. Futuros são padronizados, com câmara e **ajuste diário**. Por isso, os preços dos dois só coincidem quando os juros são determinísticos.[^martellini2003]

## Cotação
- Futuro de **taxa** (por exemplo, Libor 3M): `100 − taxa`.
- Futuro de **T-bill**: `100 − taxa de desconto`.
- Futuro de **título**: em % do nocional, como um título.

## Fator de conversão e CTD
- O ativo do contrato é **fictício** (por exemplo, cupom de 6%). O vendedor entrega um título real, e o comprador paga o **preço de fatura** = preço do futuro × **fator de conversão (CF)** + accrued.
- O CF é o preço do título entregue a uma yield igual ao cupom nocional. É **imperfeito**: favorece títulos de certas durations conforme o nível das taxas.
- O vendedor escolhe o título que maximiza `preço de fatura − custo de compra`: o **cheapest-to-deliver (CTD)**.
- **Repo implícito:** o retorno de comprar o título, financiar e entregar no futuro. **O maior repo implícito indica o CTD.**

## Paridade forward-spot e arbitragem
`Forward ≈ (Spot + accrued) × (1 + repo·t) − cupons recebidos`. Se o futuro está caro, faça **cash-and-carry** (compre o título e venda o futuro). Se está barato, faça o **reverse cash-and-carry**.

## Usos (cap. 11.6)
Especulação alavancada; travar hoje a taxa de um empréstimo ou investimento futuro; arbitragem; **hedge** de carteiras, com quantidade ≈ $duration da carteira / ($duration do CTD / CF). Veja [Hedge com futuro de título: acompanhe o CTD](../regras/derivativos-de-juros/hedge-com-futuro-acompanhe-o-ctd.md).

## Implementação
```python
from renda_fixa import conversion_factor, cheapest_to_deliver, implied_repo
cf = conversion_factor(coupon=0.05, years_to_maturity=9.5)        # simplificado
idx, ganhos = cheapest_to_deliver(98.0, [dict(clean=101, cf=1.02), dict(clean=96, cf=0.97)])
```
O fator de conversão da wiki é **simplificado** (arredonda o prazo para o semestre inteiro). As bolsas têm regras exatas por contrato. Código em [`renda_fixa.py`](../codigo/renda_fixa.py).

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), cap. 11.
