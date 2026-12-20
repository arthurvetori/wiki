---
type: Concept
title: "Swaps de juros"
description: "Troca de uma perna fixa por uma flutuante sobre um nocional. A taxa swap é a par yield da curva de swap; o spread de swap (swap menos Treasury) mede crédito bancário e liquidez."
tags: [swaps, swap-spread, irs, curva-swap, convexidade]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Swaps de juros

**Plain vanilla:** troca de fixo por flutuante (Libor no livro; hoje SOFR, €STR, CDI), com nocional constante e sem troca de principal.[^martellini2003]

## Apreçamento
- **Método zero-cupom:** o swap vale a diferença entre um título com cupom fixo e um flutuante. O flutuante vale par na data de reajuste. Logo, **taxa swap par** = `(1 − B(T_n)) / Σ δᵢ B(Tᵢ)`.
- **Método das forwards:** projete a perna flutuante pelas forwards e desconte. Coincide com o anterior em swaps simples. Swaps **não padrão** (CMS, Libor in arrears) exigem **ajuste de convexidade** na forward.

## Cotação
- **Taxa swap:** a taxa fixa que zera o swap.
- **Spread de swap:** taxa swap − yield do Treasury de mesmo prazo. Calcule contra a **par yield ajustada** da curva soberana, não contra a yield de um título específico, que tem prazo variável e efeitos de benchmark. Veja [Opere o spread de swap por z-score](../regras/gestao-ativa/opere-spread-de-swap-por-z-score.md).

## Usos (cap. 10.3)
1. Otimizar o custo de uma dívida (vantagem comparativa).
2. Converter fixo em flutuante, ou o contrário.
3. Criar ativos sintéticos (por exemplo, asset swap).
4. Hedgear carteiras contra movimentos da curva.

## Variantes
Amortizing, accreting e roller coaster; **basis swap** (flutuante contra flutuante); **CMS/CMT**; forward-starting; **inflation-linked**; Libor in arrears; zero-coupon swap. Veja também [asset swap](../../macro-trading/trades/asset-swap.md) e [receiver](../../macro-trading/trades/receiver.md) em macro-trading.

## Implementação
```python
from renda_fixa import swap_rate, swap_value_payer
k = swap_rate(dfs, accruals)          # taxa par
swap_value_payer(k, dfs, accruals)    # -> 0
```
Código em [`renda_fixa.py`](../codigo/renda_fixa.py).

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), cap. 10.
