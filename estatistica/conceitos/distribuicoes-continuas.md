---
type: Concept
title: "Distribuições contínuas: normal, lognormal, exponencial, uniforme e gama"
description: "A normal e suas propriedades, a lognormal dos preços, a exponencial sem memória dos tempos de espera, e por que a normal subestima as caudas dos retornos."
tags: [normal, lognormal, exponencial, uniforme, gama, distribuicoes]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Distribuições contínuas: normal, lognormal, exponencial, uniforme e gama

## Normal (Ross, 5.5)
- Padronização: `Z = (X − μ)/σ ~ N(0,1)`; exemplo 5.5a: com μ = 3 e σ² = 16, `P(X < 11) = Φ(2) = 0,9772`.[^ross]
- Somas de normais independentes são normais; combinações lineares também.
- Regras: 68% a ±1σ, 95% a ±1,96σ, 99,7% a ±3σ.

**Em trading:** base do VaR paramétrico, do Black-Scholes (log-retornos normais) e da maioria dos testes. Falha nas caudas: veja [fatos estilizados](fatos-estilizados-dos-retornos.md).

## Lognormal
Se `ln S` é normal, S é lognormal: preços nunca negativos, assimetria positiva. É o modelo de preço do [Black-Scholes](../../opcoes/modelos/black-scholes.md). `E[S] = exp(μ + σ²/2)`: a média do preço é maior que a exponencial da média do log, a origem da diferença entre média aritmética e geométrica dos retornos (≈ σ²/2).

## Exponencial (Ross, 5.6)
- Densidade `λe^{−λx}`, média 1/λ; **sem memória:** `P(X > s+t | X > s) = P(X > t)`.
- Tempo entre eventos de um processo de Poisson; tempo até default com intensidade constante (`P(sobreviver até t) = e^{−λt}`, como em [CDS](../../derivativos/trades/cds.md)).

## Uniforme e gama
- **Uniforme (0,1):** matéria-prima da simulação; qualquer distribuição se gera por inversão `F⁻¹(U)` ([simulação](simulacao-bootstrap-e-permutacao.md)).
- **Gama:** soma de exponenciais; a qui-quadrado é um caso particular ([qui², t e F](qui-quadrado-t-e-f.md)).

Implementação: as distribuições vêm do `scipy.stats`; os testes conferem os exemplos 5.5a em [`test_estatistica.py`](../codigo/test_estatistica.py).

[^ross]: Ross (2009), seções 5.4–5.7.
