---
type: Concept
title: "SABR"
description: "Modelo de vol estocástica para o forward de um único prazo, com fórmula assintótica para a vol implícita. Padrão em juros (swaptions, caps) e muito usado para interpolar smiles."
tags: [modelos, sabr, vol-estocastica, hagan, juros, smile]
sources:
  - id: clark2011
    resource: ../fontes/clark-2011-fx-option-pricing.md
  - id: classicos
    resource: ../fontes/artigos-classicos-de-modelos.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# SABR (Hagan, Kumar, Lesniewski e Woodward, 2002)

**Dinâmica do forward (um prazo):**
```
dF = α F^β dW₁
dα = ν α dW₂,      corr = ρ
```

| Parâmetro | Papel |
|---|---|
| `α` | nível da vol |
| `β ∈ [0,1]` | "backbone": como a vol ATM muda com o forward (β=1: lognormal; β=0: normal). Em geral é fixado, não calibrado |
| `ρ` | assimetria (skew) |
| `ν` | vol da vol: curvatura (smile) |

**Fórmula de Hagan:** uma expansão assintótica dá a vol implícita de Black diretamente, sem resolver o modelo. Por isso a calibração é praticamente instantânea.

## Trade-offs
| Prós | Contras |
|---|---|
| fórmula fechada para a vol implícita; calibração instantânea | um prazo por vez: não é um modelo de superfície inteira |
| parâmetros intuitivos; β separa o backbone da assimetria | a expansão perde precisão para prazos longos, vol de vol alta e strikes muito baixos |
| dinâmica do smile mais realista que a da vol local (o smile anda com o forward) | densidade **negativa** em strikes baixos (arbitragem) com juros baixos; existem correções (SABR deslocado, arbitrage-free SABR) |

**Uso:** padrão do mercado de **swaptions e caps**. Em FX, serve para interpolar o smile por prazo (Clark, seção 6.3.5).

## Implementação
```python
from opcoes import sabr_vol
[sabr_vol(F=1.0, K=k, T=1.0, alpha=0.2, beta=0.5, rho=-0.3, nu=0.4) for k in (0.8, 1.0, 1.2)]
```
Os testes verificam o caso limite lognormal (β=1, ν=0 → vol = α em qualquer strike), o skew gerado por ρ < 0 e a continuidade no ATM. Código em [`opcoes.py`](../codigo/opcoes.py).

[^clark2011]: Clark (2011), seção 6.3.5.
