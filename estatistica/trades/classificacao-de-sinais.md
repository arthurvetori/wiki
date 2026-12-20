---
type: Trade Type
title: "Aplicação: classificar sinais com regressão logística"
description: "Prever um resultado binário (o trade vai dar certo? haverá default? o mercado sobe?) com regressão logística, e avaliar a previsão com tabelas de acerto e probabilidades calibradas."
tags: [regressao-logistica, classificacao, probabilidade, machine-learning, aplicacao]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Aplicação: classificar sinais com regressão logística

**Modelo (Ross, 9.11):** `P(Y=1 | x) = 1/(1 + e^{−(α + βx)})`. O log da razão de chances `ln(p/(1−p))` é linear em x. Estima-se por máxima verossimilhança.[^ross]

**Usos em trading:**
- Probabilidade de um sinal atingir o alvo antes do stop (meta-labeling, em López de Prado).
- Probabilidade de default a partir de indicadores contábeis.
- Probabilidade de recessão a partir da inclinação da curva ([curva e recessão](../../macro-trading/conceitos/curva-e-recessao.md)).

**Avaliação:**
- **Calibração:** entre os casos com probabilidade prevista de 70%, cerca de 70% devem acontecer. Teste com [qui-quadrado](../conceitos/testes-de-aderencia-e-independencia.md) por faixas.
- **Taxa base:** com eventos raros, um classificador que diz sempre "não" acerta muito. Avalie com precisão, recall e a lógica de [Bayes](../conceitos/probabilidade-condicional-e-bayes.md).
- **Validação fora da amostra** e sem vazamento temporal ([validação](../../trading-quantitativo/conceitos/validacao-walk-forward-e-cv-purgada.md)).

**Do classificador ao trade:** a probabilidade vira tamanho de posição (mais confiança, mais tamanho), não só uma decisão sim/não.

[^ross]: Ross (2009), seção 9.11.

## Regras que usam este trade

<!-- regras:auto -->
* [Confira os resíduos antes de confiar na regressão](../regras/modelagem/confira-os-residuos-da-regressao.md) - Coeficientes, erros-padrão e previsões só valem se os resíduos se comportam como ruído. Plote os resíduos padronizados; se houver funil, curva ou ondas, corrija com ponderação, transformação ou erros robustos.
* [Encolha estimativas ruidosas na direção de uma referência](../regras/modelagem/encolha-estimativas-ruidosas.md) - Retornos esperados, betas e covariâncias estimados são ruidosos; otimizadores amplificam o ruído. Combine a estimativa com uma referência (zero, a média, o equilíbrio), com peso pela precisão.
* [O p-valor não é a probabilidade de a estratégia ser falsa](../regras/inferencia/p-valor-nao-e-probabilidade-da-hipotese.md) - O p-valor é a chance de um resultado tão bom se a estratégia não tivesse valor. A probabilidade de a estratégia ter valor depende também de quão raras são as boas ideias e de quantas foram testadas.
* [Teste o sinal por permutação](../regras/monitoramento-e-simulacao/teste-o-sinal-por-permutacao.md) - Embaralhe o sinal no tempo (ou entre ativos) muitas vezes e refaça o backtest. Se o resultado real não se destaca da distribuição embaralhada, o sinal não tem informação, por melhor que pareça.
<!-- /regras:auto -->
