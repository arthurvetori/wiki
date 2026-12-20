---
type: Concept
title: "VaR e expected shortfall"
description: "VaR é o percentil da perda num horizonte; ES é a perda média além dele. Calculam-se por simulação histórica ou por modelos (normal, delta-gama, Monte Carlo), com volatilidades e correlações atualizadas por EWMA ou GARCH."
tags: [var, expected-shortfall, simulacao-historica, delta-gama, ewma, garch, backtesting]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# VaR e expected shortfall

## Definições (cap. 22)
- **VaR:** "temos X% de certeza de não perder mais que V nos próximos N dias".
- **Expected shortfall (ES):** a perda **esperada dado** que ela passou do VaR. Ao contrário do VaR, é **subaditivo** (respeita a diversificação) e vê o tamanho da cauda. Basileia passou do VaR de 99% para o **ES de 97,5%** no risco de mercado (FRTB).[^hull2022]

## Métodos
| Método | Como | Prós | Contras |
|---|---|---|---|
| **Simulação histórica** | aplica à carteira atual as variações de cada dia do histórico | sem hipótese de distribuição | depende da janela; poucos pontos na cauda |
| **Modelo (normal, linear)** | desvio do P&L a partir de volatilidades e correlações | analítico, rápido | caudas finas; só para carteiras lineares |
| **Delta-gama + Monte Carlo** | aproxima o P&L de opções com delta e gama e simula | trata convexidade | aproximação local |
| **Monte Carlo cheio** | reprecifica tudo em cada cenário | o mais geral | caro |

**Escala:** `VaR(N dias) ≈ VaR(1 dia)·√N` sob retornos independentes. **Backtesting:** conte as exceções (dias com perda acima do VaR) e compare com o esperado.

## Volatilidades e correlações (cap. 23)
- **EWMA:** `σ²ₙ = λσ²ₙ₋₁ + (1−λ)u²ₙ₋₁` (RiskMetrics: λ = 0,94).
- **GARCH(1,1):** acrescenta um peso para a variância de longo prazo (reversão à média). Os parâmetros são estimados por máxima verossimilhança.
- As mesmas ideias valem para **covariâncias**. A matriz precisa ser positiva semidefinida.
- Veja [volatilidade histórica](../../opcoes/conceitos/volatilidade-historica.md) (implementação de EWMA e GARCH).

## Implementação
```python
from derivativos import var_es_historical, var_es_normal
var_es_normal(sigma=1.0, level=0.99)      # (2,326, 2,665)
var_es_historical(pnl_array, level=0.99)
```
Código em [`derivativos.py`](../codigo/derivativos.py).

[^hull2022]: Hull (2022), caps. 22 e 23.
