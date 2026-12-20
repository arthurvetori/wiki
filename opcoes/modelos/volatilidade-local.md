---
type: Concept
title: "Volatilidade local (Dupire)"
description: "Uma vol que depende do preço e do tempo, σ(S,t), escolhida para reproduzir exatamente todas as vanillas de hoje. Fita a superfície, mas prevê um smile futuro achatado demais."
tags: [modelos, volatilidade-local, dupire, sticky-strike, cev]
sources:
  - id: clark2011
    resource: ../fontes/clark-2011-fx-option-pricing.md
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
  - id: classicos
    resource: ../fontes/artigos-classicos-de-modelos.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Volatilidade local (Dupire)

**Pergunta de Dupire (1994):** existe uma função `σ_loc(S,t)` tal que o processo `dS = (r−q)S dt + σ_loc(S,t) S dW` reproduza **todas** as vols implícitas de hoje? Sim, e ela é única.[^clark2011]

**Como sai:** a segunda derivada do preço da call no strike é a densidade neutra ao risco (Breeden-Litzenberger). A equação de Fokker-Planck liga essa densidade à vol. Em preços:

`σ²_loc(K,T) = [∂C/∂T + (r−q)K ∂C/∂K + qC] / [½ K² ∂²C/∂K²]`

Na forma de **variância total** `w(y,T) = σ²_impl·T`, com `y = ln(K/F)` (Gatheral), que é mais estável numericamente:

`σ²_loc = ∂w/∂T / [1 − (y/w)∂w/∂y + ¼(−¼ − 1/w + y²/w²)(∂w/∂y)² + ½ ∂²w/∂y²]`

Clark observa que, em FX, a superfície é cotada por delta. A forma em log-moneyness é a mais natural.[^clark2011]

## Intuição
- Sem smile, a vol local é só a **vol forward instantânea**: `σ²_loc(t) = ∂(σ²_impl T)/∂T`.
- Com skew negativo, a vol local cai com o preço **duas vezes mais rápido** que a implícita cai com o strike (regra de bolso).

## Trade-offs
| Prós | Contras |
|---|---|
| fita **exatamente** a superfície de vanillas | **smile forward achatado demais**: subestima o skew futuro (Clark, 6.1) |
| modelo 1D: PDE ou MC baratos | dinâmica sticky strike: o smile não anda com o spot |
| sem parâmetros a calibrar (a superfície é o dado) | instável: depende de derivadas da superfície, então precisa de superfície lisa e sem arbitragem |
| base do [LSV](lsv.md) | produtos de vol forward (cliquets) ficam baratos demais |

**Parente paramétrico:** o **CEV** (`σ(S) = σ₀·S^(β−1)`) dá um skew com um parâmetro. Natenberg comenta que ele pegou pouco entre traders pela complexidade e pelas entradas extras.[^natenberg2015]

## Implementação
```python
from opcoes import dupire_local_vol
iv = lambda K, T: 0.20 - 0.10 * math.log(K / 100)          # superfície com skew
dupire_local_vol(iv, S=100, K=90, T=1.0, r=0.03, q=0.0)
```
Usa diferenças finitas na variância total. Os testes verificam dois casos analíticos: superfície plana (vol local = implícita) e só estrutura a termo (vol local = vol forward instantânea). Código em [`opcoes.py`](../codigo/opcoes.py).

[^clark2011]: Clark (2011), cap. 5 e seção 6.1.
[^natenberg2015]: Natenberg (2015), cap. 23.
