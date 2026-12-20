---
type: Concept
title: "Cointegração e processo de Ornstein-Uhlenbeck"
description: "A base estatística da reversão à média: quando uma combinação de preços é estacionária, como estimar a razão de hedge, a velocidade de reversão e a meia-vida."
tags: [cointegracao, ornstein-uhlenbeck, meia-vida, reversao-a-media, engle-granger]
x-wiki-asset-class: [quant-acoes]
sources:
  - id: arbest
    resource: ../fontes/arbitragem-estatistica-e-microestrutura.md
    title: "Referências de arbitragem estatística e microestrutura"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Cointegração e processo de Ornstein-Uhlenbeck

## Cointegração
Duas séries de preços y e x são cointegradas se, apesar de cada uma andar como passeio aleatório, existe β tal que `s = y − β·x` é estacionária.[^eg1987] Correlação alta de retornos **não** basta: duas ações podem ter retornos correlacionados e preços que se afastam para sempre.

**Teste de Engle-Granger (duas etapas):**
1. Regrida y em x por MQO e obtenha β e os resíduos s.
2. Teste raiz unitária (ADF) nos resíduos, com valores críticos próprios de cointegração (mais exigentes que os do ADF comum).

Alternativa com mais de dois ativos: teste de Johansen.

## Ornstein-Uhlenbeck
O spread estacionário é modelado como `ds = θ(μ − s)dt + σdW`. Em tempo discreto, regride-se `Δs_t = a + b·s_{t−1} + ε`:
- velocidade de reversão: `θ ≈ −ln(1+b)` por período;
- **meia-vida:** `ln 2 / θ`, o tempo esperado para o desvio cair à metade;
- desvio de equilíbrio: `σ_eq = σ/√(2θ)`, usado para o z-score.

## Para que serve a meia-vida
- **Filtro:** pares com meia-vida maior que o horizonte de operação não servem.
- **Janela:** use algo da ordem da meia-vida para médias móveis e z-scores.
- **Saída por tempo:** se o spread não voltou em 2 a 3 meias-vidas, a relação pode ter quebrado.

Avellaneda e Lee (2010) usam exatamente esse modelo nos resíduos de cada ação e operam o "s-score" `(s − μ)/σ_eq`.[^al2010]

Implementação: `hedge_ratio`, `ou_half_life`, `zscore` em [`quant.py`](../codigo/quant.py).

[^eg1987]: Engle e Granger (1987), *Econometrica* 55(2).
[^al2010]: Avellaneda e Lee (2010), *Quantitative Finance* 10(7).
