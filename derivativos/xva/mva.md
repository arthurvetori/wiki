---
type: Concept
title: "MVA (margin valuation adjustment)"
description: "MVA é o custo de financiar a margem inicial exigida por CCPs ou pelas regras de margem bilateral, ao longo da vida da operação: Σ (s_f − s_IM)·E[IM(t)]·D(t)·S(t)·Δt. Exige projetar a margem inicial futura (VaR/SIMM) em cada cenário."
tags: [mva, margem-inicial, ccp, simm, umr, financiamento]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
  - id: xva-refs
    resource: ../fontes/referencias-xva-e-regulacao.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# MVA (margin valuation adjustment)

## De onde vem (cap. 9.2)
Depois da crise, os derivativos padrão entre instituições financeiras passaram a ir para **CCPs**. Os não compensados ficaram sujeitos a **margem inicial bilateral** (regras BCBS-IOSCO, em fases até 2022). A margem inicial é dinheiro (ou títulos) **parado**. Se o custo de financiá-la supera o que ela rende, há um custo: o **MVA**.[^hull2022]

`MVA ≈ Σ (s_f − s_IM)·E[IM(t)]·D(t)·S(t)·Δt`

- `E[IM(t)]` é a margem inicial **esperada** em cada data futura.
- `s_f − s_IM` é o custo de captação menos a remuneração da margem.

## Como projetar a margem inicial
- **CCPs:** modelos próprios, em geral VaR ou ES históricos de 99% a 99,7% em 5 a 10 dias.
- **Bilateral:** o **ISDA SIMM** (modelo de sensibilidades padronizado da indústria) ou a tabela regulatória.
- **Dentro de um Monte Carlo:** recalcular a margem inicial em cada cenário e data é caro. Usam-se aproximações por regressão, sensibilidades projetadas ou redes neurais.

**Proxy simples** (no código): margem inicial ≈ VaR de 99% em 10 dias de uma posição linear = `2,33 × sensibilidade × σ_diária × √10`.

## Pontos do livro
- **Calcule no portfólio:** a margem inicial é calculada sobre todo o portfólio na CCP. Uma operação nova pode **reduzir** a margem se compensar outras, e então o MVA incremental é **negativo**.
- As **contribuições ao fundo de garantia** das CCPs se parecem com margem inicial do ponto de vista do financiamento.
- O mesmo debate do [FVA](fva.md): com custo **marginal**, a margem inicial (investimento de baixo risco) custa pouco. Com custo **médio**, custa muito.
- O banco pode escolher a moeda e o tipo de colateral (caixa ou T-bills com haircut). Otimizar isso é um problema à parte.

## Implementação
```python
from derivativos import initial_margin_proxy, mva
im = initial_margin_proxy(mtm_sensitivity=1e6, sigma_daily=0.01)    # ~73,6 mil
mva(expected_im=[im]*4, times=[0.5, 1, 1.5, 2], funding_spread=0.012, im_remuneration_spread=0.002, r=0.03)
```
O teste mostra MVA zero quando a margem é remunerada ao custo de captação. Código em [`derivativos.py`](../codigo/derivativos.py).

[^hull2022]: Hull (2022), seções 9.2 e 9.4.
