---
type: Concept
title: "Regressão linear: mínimos quadrados, inferência e resíduos"
description: "Regressão simples e múltipla por mínimos quadrados, inferência sobre os coeficientes, R², análise de resíduos, transformações, mínimos quadrados ponderados e regressão logística. A ferramenta mais usada em finanças, e a mais mal usada."
tags: [regressao, minimos-quadrados, r2, residuos, wls, logistica, regressao-a-media]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Regressão linear: mínimos quadrados, inferência e resíduos

## Modelo e estimadores (Ross, 9.1–9.4)
`Y = α + βx + e`, com erros independentes, média zero e variância constante σ².
- `B = Sxy/Sxx`, `A = ȳ − B·x̄`; `SSR = Σ(yᵢ − A − Bxᵢ)²`; `s² = SSR/(n−2)`.
- Com erros normais: `(B − β)/√(s²/Sxx) ~ tₙ₋₂`. Isso dá intervalos e testes para β, e intervalos de **previsão** (mais largos que os da média).
- Exemplo 9.2a (umidade × teor de água, 15 dias): `Y = −2,51 + 0,32x`, Sxx = 1287,73, Sxy = 416,2, SSR = 13,08.[^ross]

## R² e correlação (9.5)
`R² = 1 − SSR/Syy` = fração da variação explicada; na regressão simples é o quadrado da correlação amostral.

## Diagnóstico pelos resíduos (9.6)
Plote os **resíduos padronizados** contra x e contra o tempo. Padrões indicam problemas:
- funil → variância não constante → [mínimos quadrados ponderados](../regras/modelagem/confira-os-residuos-da-regressao.md) (9.8), com pesos ∝ 1/variância;
- curva → relação não linear → transformação (9.7) ou polinômio (9.9);
- ondas no tempo → autocorrelação → erros-padrão errados.

## Regressão à média (9.4c)
Galton: filhos de pais muito altos são altos, mas menos que os pais. Sempre que uma variável é medida com ruído, os extremos tendem a voltar para a média na medida seguinte ([regra](../regras/modelagem/espere-regressao-a-media.md)).

## Múltipla e logística (9.10–9.11)
- **Múltipla:** `Y = Xβ + e`, `β̂ = (XᵀX)⁻¹XᵀY`. Base dos [modelos de fator](../../trading-quantitativo/conceitos/modelos-de-fator.md) e do hedge com vários instrumentos.
- **Logística:** para resultados binários, `P(Y=1) = 1/(1 + e^{−(α+βx)})`. Em trading: probabilidade de um trade dar certo, de um default, de uma alta.

## Em trading
Beta de uma ação, razão de hedge, sensibilidade a fatores, previsão de retornos. Os riscos: [regressão espúria](../regras/modelagem/nao-regrida-precos-em-precos.md), erros autocorrelacionados, coeficientes instáveis no tempo e outliers que dominam o ajuste.

Implementação: `ols`, `wls`, `durbin_watson` em [`estatistica.py`](../codigo/estatistica.py).

[^ross]: Ross (2009), cap. 9, exemplo 9.2a.
