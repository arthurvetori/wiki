---
type: Concept
title: "Hedge dinâmico: como o gamma vira dinheiro"
description: "Quem compra uma opção e faz hedge de delta ganha quando a vol realizada supera a implícita paga, e perde no caso contrário. O P&L diário é ½·Γ·S²·(σ²_realizada − σ²_implícita)·dt."
tags: [hedge-dinamico, gamma, theta, delta-neutro, vol-realizada, pnl]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Hedge dinâmico

**A ideia (Natenberg, cap. 8):** compre uma opção "barata" (implícita abaixo da sua previsão), fique delta-neutro vendendo o ativo e **reajuste** o hedge periodicamente. Cada reajuste realiza um pequeno ganho: comprado em gamma, você vende o ativo depois de altas e compra depois de quedas. No vencimento, a soma desses ganhos menos o theta pago tende ao valor teórico menos o preço pago.[^natenberg2015]

## A conta do dia a dia
Para uma posição delta-neutra, num intervalo curto:

`P&L ≈ ½ · Γ · S² · [(ΔS/S)² − σ²_impl · Δt]`

- O primeiro termo é o ganho do gamma com o movimento realizado.
- O segundo é o theta: o custo de carregar o gamma à vol implícita.
- Somando até o vencimento: `P&L ≈ ½ ∫ Γ S² (σ²_real − σ²_impl) dt`. Quem está **comprado** em opções ganha se a vol **realizada** for maior que a **implícita** paga.

## Consequências
- **No vencimento, só a realizada importa.** Variações da implícita no meio do caminho mudam o P&L marcado a mercado, mas não o resultado final de quem segura e faz hedge. Veja [a regra](../regras/volatilidade/realizada-decide-no-vencimento.md).
- **O caminho importa.** O ganho é ponderado pelo gamma (`Γ S²`): movimentos que acontecem perto do strike e perto do vencimento pesam mais. Por isso o resultado tem dispersão mesmo quando a vol média realizada é a esperada.
- **Frequência de ajuste:** ajustar raramente aumenta a dispersão do resultado, e ajustar demais aumenta o custo de transação. Natenberg lista quatro critérios: intervalos fixos, limite de delta, "feeling" e não ajustar. Veja [Escolha como vai ajustar o delta antes de entrar](../regras/estrategias/plano-de-ajuste-de-delta.md).
- **Com que vol calcular o delta?** Hedgear com o delta da vol **implícita** deixa o P&L dependente do caminho. Hedgear com o delta da vol **realizada** (se você a soubesse) trava o lucro, mas a marcação a mercado oscila.

## Simulação na wiki
`hedge_pnl_simulation` vende uma call à vol implícita, faz hedge diário e simula o ativo com outra vol realizada:
```python
from opcoes import hedge_pnl_simulation
hedge_pnl_simulation(S=100, K=100, T=0.25, r=0, sigma_implied=0.25, sigma_realized=0.15)
# média > 0: vendeu 25%, realizou 15%; o ganho médio é aproximadamente vega × 10 pontos
```
O teste confirma o sinal (lucro quando a implícita supera a realizada, prejuízo no caso contrário) e a ordem de grandeza (vega × diferença de vol). Código em [`opcoes.py`](../codigo/opcoes.py).

[^natenberg2015]: Natenberg (2015), caps. 8 e 20.
