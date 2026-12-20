---
type: Concept
title: "Heston (volatilidade estocástica)"
description: "A variância segue um processo com reversão à média e é correlacionada com o preço. Gera smile e skew com 5 parâmetros, tem preço semi-fechado por Fourier e uma dinâmica de smile realista."
tags: [modelos, heston, vol-estocastica, fourier, sticky-delta, feller]
sources:
  - id: clark2011
    resource: ../fontes/clark-2011-fx-option-pricing.md
  - id: classicos
    resource: ../fontes/artigos-classicos-de-modelos.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Heston (1993)

**Dinâmica:**
```
dS = (r − q) S dt + √v S dW₁
dv = κ(θ − v) dt + ξ √v dW₂,      corr(dW₁, dW₂) = ρ
```

| Parâmetro | Significado | Efeito no smile |
|---|---|---|
| `v₀` | variância inicial | nível da vol curta |
| `θ` | variância de longo prazo | nível da vol longa |
| `κ` | velocidade de reversão | inclinação da estrutura a termo |
| `ξ` | vol da vol | **curvatura** (butterfly) |
| `ρ` | correlação spot-vol | **assimetria** (risk reversal): ρ < 0 gera skew negativo |

## Por que é popular
- **Preço semi-fechado:** a função característica de `ln S_T` é conhecida, então o preço sai de uma integral (métodos de Fourier, Clark 2.15 e 6.5). A calibração fica rápida.[^clark2011]
- **Dinâmica realista:** a vol é aleatória e reverte à média. O smile **anda com o spot** (sticky delta) e o smile forward fica com formato razoável.

## Trade-offs
| Prós | Contras |
|---|---|
| poucos parâmetros com interpretação clara | não fita bem todo o smile, sobretudo **asas de prazos curtos** (precisaria de saltos) |
| Fourier rápido para vanillas | **condição de Feller** (`2κθ ≥ ξ²`) costuma ser violada na calibração; a variância encosta em zero e esquemas numéricos sofrem (Clark mostra violação mesmo com 65% de mistura no LSV) |
| boa base para produtos de vol forward | parâmetros instáveis no tempo; `κ` e `ξ` se compensam |
| — | pura vol estocástica é sticky delta; o mercado fica entre sticky delta e sticky strike, por isso o [LSV](lsv.md) |

**Armadilha numérica:** a forma "original" da função característica tem descontinuidades no logaritmo complexo para prazos longos. A forma de Albrecher et al. ("little Heston trap") evita isso. É a usada no código.

## Implementação
```python
from opcoes import heston_price, implied_vol
p = heston_price(S=100, K=90, T=1, r=0.05, q=0, kappa=1.5, theta=0.04, xi=0.6, rho=-0.7, v0=0.04)
implied_vol(p, 100, 90, 1, 0.05, 0)   # vol do smile em K=90
```
Integração numérica com `scipy.integrate.quad`. Os testes verificam: vol da vol ≈ 0 recupera o Black-Scholes; a paridade put-call vale; e ρ negativo produz skew negativo. Código em [`opcoes.py`](../codigo/opcoes.py).

[^clark2011]: Clark (2011), seções 2.15, 6.3.1, 6.5 e 6.8.
