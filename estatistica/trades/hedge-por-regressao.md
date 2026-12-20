---
type: Trade Type
title: "Aplicação: hedge e beta por regressão"
description: "Estimar a razão de hedge ou o beta regredindo os retornos do ativo nos do instrumento de hedge. O coeficiente é a razão de mínima variância; o R² diz quanto do risco o hedge elimina."
tags: [regressao, beta, hedge, minima-variancia, aplicacao]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Aplicação: hedge e beta por regressão

**Montagem:** regredir `r_ativo = α + β·r_hedge + e` por mínimos quadrados (Ross, cap. 9).[^ross]
- **β** é a razão de hedge de mínima variância (a mesma `h* = ρσ_S/σ_F` do [Hull](../../derivativos/regras/hedge/hedge-otimo-nao-e-um-para-um.md)).
- **R²** é a fração da variância eliminada pelo hedge; `1 − R²` é o risco que sobra (risco de base).
- O **intervalo de confiança de β** diz quão incerta é a razão de hedge.

**Cuidados:**
- **Retornos, não preços:** regredir níveis de preço produz β e R² espúrios ([regra](../regras/modelagem/nao-regrida-precos-em-precos.md)). A exceção é a cointegração (pares), com testes próprios.
- **Frequência:** use a frequência do horizonte do hedge; dados diários de ativos que fecham em horários diferentes subestimam β (use semanais ou some retornos de dias adjacentes).
- **Estabilidade:** β muda com o tempo; reestime em janelas móveis e confira os resíduos ([regra](../regras/modelagem/confira-os-residuos-da-regressao.md)).
- **Encolhimento:** betas de ações individuais extremos tendem a voltar para 1 (ajuste de Blume, uma forma de [regressão à média](../regras/modelagem/espere-regressao-a-media.md)).

Implementação: `ols` em [`estatistica.py`](../codigo/estatistica.py).

[^ross]: Ross (2009), cap. 9.

## Regras que usam este trade

<!-- regras:auto -->
* [Confira os resíduos antes de confiar na regressão](../regras/modelagem/confira-os-residuos-da-regressao.md) - Coeficientes, erros-padrão e previsões só valem se os resíduos se comportam como ruído. Plote os resíduos padronizados; se houver funil, curva ou ondas, corrija com ponderação, transformação ou erros robustos.
* [Encolha estimativas ruidosas na direção de uma referência](../regras/modelagem/encolha-estimativas-ruidosas.md) - Retornos esperados, betas e covariâncias estimados são ruidosos; otimizadores amplificam o ruído. Combine a estimativa com uma referência (zero, a média, o equilíbrio), com peso pela precisão.
* [Espere regressão à média nos extremos](../regras/modelagem/espere-regressao-a-media.md) - O gestor do ano, o fundo campeão e o beta mais alto tendem a ficar menos extremos na medição seguinte, porque parte do resultado era ruído. Desconte os extremos antes de decidir.
* [Não regrida preços em preços: use retornos ou teste cointegração](../regras/modelagem/nao-regrida-precos-em-precos.md) - Duas séries com tendência têm correlação e R² altos mesmo sem relação nenhuma (regressão espúria). Regrida retornos em retornos; regredir níveis só faz sentido com cointegração testada.
<!-- /regras:auto -->
