---
type: Concept
title: "Controle estatístico de processos: Shewhart, EWMA e CUSUM"
description: "Cartas de controle para detectar quando um processo sai do normal. Shewhart pega saltos grandes; EWMA e CUSUM pegam desvios pequenos e persistentes mais cedo. Em trading: detectar que uma estratégia parou de funcionar."
tags: [controle-de-qualidade, shewhart, ewma, cusum, monitoramento, quebra-estrutural]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
  - id: ext
    resource: ../fontes/referencias-estatistica-financeira.md
    title: "Referências de estatística financeira"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Controle estatístico de processos: Shewhart, EWMA e CUSUM

## Cartas (Ross, cap. 13)
| Carta | Estatística | Limites | Detecta |
|---|---|---|---|
| **X̄ (Shewhart)** | média de cada subgrupo de n | `μ ± 3σ/√n` | saltos grandes |
| **S** | desvio de cada subgrupo | a partir da distribuição de S | mudança de dispersão |
| **Média móvel** | média das últimas k observações | `μ ± 3σ/√k` | desvios moderados |
| **EWMA** | `Wₜ = αXₜ + (1−α)Wₜ₋₁`, W₀ = μ | `μ ± 3σ√(α/(2−α))` (assintótico) | desvios pequenos e persistentes |
| **CUSUM** | `Sₜ = max(0, Sₜ₋₁ + Xₜ − μ − dσ)` | alarme em Sₜ > hσ | desvios pequenos e persistentes, com o menor atraso médio |

O exemplo 13.6c aplica a EWMA com α = 2/9 a uma série em que a média sobe de 10 para 11; a EWMA sinaliza a mudança que a carta X̄ demora a ver.[^ross] O CUSUM vem de Page (1954).[^page]

## Trade-off
Limites mais apertados detectam mais cedo e dão mais **falsos alarmes**. Mede-se pelo **ARL** (average run length): tempo médio até o alarme com o processo sob controle (deve ser longo) e fora de controle (deve ser curto).

## Em trading
- **Estratégia que parou de funcionar:** monitore o retorno diário (ou o resíduo contra o esperado do backtest) com CUSUM; o alarme dispara após uma sequência de resultados piores que o esperado, mesmo sem nenhum dia extremo ([regra](../regras/monitoramento-e-simulacao/monitore-com-cusum-ou-ewma.md)).
- **Execução:** slippage médio subindo aos poucos.
- **Risco:** a própria volatilidade EWMA (RiskMetrics) é uma média exponencial.

Implementação: `xbar_limits`, `ewma_chart`, `cusum` em [`estatistica.py`](../codigo/estatistica.py).

[^ross]: Ross (2009), cap. 13, exemplos 13.6a e 13.6c.
[^page]: Page (1954), *Biometrika* 41.
