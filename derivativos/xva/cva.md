---
type: Concept
title: "CVA (credit valuation adjustment)"
description: "CVA é o valor presente da perda esperada por default da contraparte: Σ q_i·v_i, com probabilidades neutras ao risco tiradas dos spreads e exposições esperadas simuladas. Depende do netting, do colateral e da correlação entre exposição e default (wrong-way risk)."
tags: [cva, contraparte, exposicao, wrong-way-risk, hazard-rate, capital-cva]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
  - id: xva-refs
    resource: ../fontes/referencias-xva-e-regulacao.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# CVA (credit valuation adjustment)

## Fórmula (caps. 9 e 24)
Divida a vida do portfólio em `N` intervalos:

`CVA = Σᵢ qᵢ·vᵢ`

- `qᵢ` é a probabilidade **neutra ao risco** de default da contraparte no intervalo `i`, tirada da curva de **spreads**: `qᵢ = e^(−s(tᵢ₋₁)tᵢ₋₁/(1−R)) − e^(−s(tᵢ)tᵢ/(1−R))`.
- `vᵢ` é o VP da perda esperada se o default ocorrer no meio do intervalo: `(1 − R) × VP da EE`, com a EE de um Monte Carlo neutro ao risco do portfólio **inteiro** com a contraparte, considerando o colateral.[^hull2022]

## Exemplos do livro (testados no código)
1. **Opção única sem colateral:** uma opção de Black-Scholes de US$ 3, com 2 anos e um vendedor com spread de 1,5%, vale `3·e^(−0,015·2) = 2,91` (desconte o payoff à taxa do emissor).
2. **Forward de ouro:** o banco compra 1 milhão de onças em 2 anos a US$ 1.500. Os dados: F₀ = 1.600, σ = 20%, r = 5%, R = 30%, probabilidades de default de 2% e 3% nos dois anos. Com `v₁ = 92,67` e `v₂ = 130,65`, o **CVA = 5,77** por onça. O valor sem default de 90,48 cai para **84,71**.

## O que muda o CVA
- **Netting:** uma operação nova pode **reduzir** o CVA se compensar a exposição existente. O CVA é **incremental ao portfólio**, não da operação isolada. Veja [CVA é do portfólio](../regras/xva/cva-e-do-portfolio-nao-do-trade.md).
- **Colateral:** reduz, mas não zera, por causa do período de margem de risco. Veja [exposição](exposicao-e-netting.md).
- **Wrong-way risk:** quando a **exposição cresce justamente quando o default fica mais provável** (por exemplo, vender proteção de CDS a um banco correlacionado, ou um swap em moeda forte com uma empresa endividada nessa moeda). O cálculo padrão supõe independência e **subestima**. *Right-way risk* é o contrário. Veja [regra](../regras/xva/cuidado-com-wrong-way-risk.md).

## Gestão e capital
- A CVA de cada contraparte é um **derivativo**: tem gregas de mercado e de **spread de crédito**. Os bancos a hedgeiam com **CDS** (single-name ou índice). Veja [Hedge de CVA](../trades/hedge-de-cva.md).
- **Capital de risco de CVA** (Basileia III, revisões de 2017–2020): abordagens **BA-CVA** (básica, padrão) e **SA-CVA** (sensibilidades, com aprovação do supervisor), em que os hedges reconhecidos reduzem o capital. Bancos pequenos têm tratamento simplificado. Veja as [referências](../fontes/referencias-xva-e-regulacao.md).

## Implementação
```python
from derivativos import forward_expected_exposure_pv, cva_discrete, interval_default_probs
v = [0.7 * forward_expected_exposure_pv(1600, 1500, 0.2, 0.05, 2.0, t) for t in (0.5, 1.5)]
cva_discrete([0.02, 0.03], v)                  # 5,77
```
Código em [`derivativos.py`](../codigo/derivativos.py).

[^hull2022]: Hull (2022), seções 9.1 e 24.7.
