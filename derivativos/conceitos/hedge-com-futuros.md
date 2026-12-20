---
type: Concept
title: "Hedge com futuros: razão de mínima variância, risco de base e beta"
description: "O hedge ótimo não é 1:1: a razão de mínima variância é ρ·σS/σF. O risco de base (spot − futuro) permanece. Futuros de índice ajustam o beta de uma carteira."
tags: [hedge, risco-de-base, minima-variancia, beta, stack-and-roll]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Hedge com futuros: razão de mínima variância, risco de base e beta

## Curto ou comprado (cap. 3)
- **Hedge vendido:** quem tem (ou terá) o ativo e perde se o preço cair.
- **Hedge comprado:** quem vai comprar o ativo e perde se o preço subir.

## Risco de base
**Base = spot − futuro** no momento de encerrar o hedge. Ela é incerta porque o ativo hedgeado pode não ser o do contrato, a data pode não coincidir e há o custo de carregamento. O hedge troca risco de **preço** por risco de **base**, que costuma ser bem menor.[^hull2022]

## Razão de mínima variância
`h* = ρ·σ_S/σ_F`, a inclinação da regressão das variações do spot nas do futuro. Número de contratos: `N* = h*·Q_A/Q_F`.

**Exemplo do livro:** uma companhia aérea hedgeia querosene com futuros de heating oil. Com `σ_F = 0,0313`, `σ_S = 0,0263` e `ρ = 0,928`, o resultado é `h* = 0,78`. Para 2 milhões de galões em contratos de 42.000 galões, são cerca de **37 contratos**. A correção para o ajuste diário ("tailing") usa os valores em vez das quantidades.

## Futuros de índice e beta
- Para zerar o risco sistemático: `N* = β·V_A/V_F`. No exemplo do livro, com uma carteira de US$ 5,05 milhões, β = 1, índice em 1.010 e multiplicador de 250, são **20 contratos**.
- Para levar o beta de `β` para `β*`: `(β* − β)·V_A/V_F` (negativo = vender).

## Stack and roll
Sem futuros longos líquidos, empilha-se contratos curtos e rola-se. Isso cria risco de **caixa** pelas margens. Veja [Rolagem de hedge gera risco de caixa](../regras/hedge/rolagem-gera-risco-de-caixa.md) e o caso Metallgesellschaft.

## Por que muitas empresas não hedgeiam
Os acionistas diversificam sozinhos. Se os concorrentes não hedgeiam, hedgear pode **aumentar** o risco relativo. E o tesoureiro é criticado quando o hedge perde e o ativo ganha.

## Implementação
```python
from derivativos import min_variance_hedge_ratio, hedge_contracts, beta_hedge_contracts
h = min_variance_hedge_ratio(0.0263, 0.0313, 0.928)    # 0,78
hedge_contracts(h, 2_000_000, 42_000)                   # ~37
```
O teste reproduz os números do livro. Código em [`derivativos.py`](../codigo/derivativos.py).

[^hull2022]: Hull (2022), cap. 3.
