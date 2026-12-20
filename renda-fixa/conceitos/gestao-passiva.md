---
type: Concept
title: "Gestão passiva e medida de performance em renda fixa"
description: "Replicar um índice de bonds comprando tudo é inviável; usa-se amostragem estratificada, minimização de tracking error, réplica por fatores ou derivativos. Medir performance exige retornos geométricos e benchmarks adequados."
tags: [indexacao, tracking-error, estratificacao, fatores, performance, style-analysis]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Gestão passiva e medida de performance

## Por que não replicar tudo (cap. 7)
Os índices de renda fixa têm milhares de títulos, muitos ilíquidos, que vencem ou são substituídos o tempo todo.[^martellini2003]

| Método | Como | Prós | Contras |
|---|---|---|---|
| **Amostragem estratificada** (cell matching) | divide o índice em células (prazo, cupom, setor, rating) e replica os pesos de cada célula | simples, intuitivo | ignora correlações entre células; muitas células exigem muitos títulos |
| **Minimização de tracking error** | otimiza os pesos para minimizar a variância da diferença de retorno | usa a estrutura de covariância | depende de uma **boa matriz de covariância**, que é difícil de estimar (os autores sugerem técnicas para reduzir o ruído) |
| **Réplica por fatores** | iguala a exposição aos fatores (nível, inclinação, curvatura, spreads) | poucos parâmetros; robusto | exige um bom modelo de fatores |
| **Derivativos** | futuros e swaps | baratos e líquidos | risco de base; rolagem |

Os fatores são os mesmos do [hedge por fatores](hedge-por-fatores.md).

## Medida de performance (cap. 9)
- Use **média geométrica**, não aritmética, quando há vários períodos.
- Use o retorno **ponderado pelo dinheiro** (dollar-weighted) quando o gestor controla aportes e resgates, e o **ponderado pelo tempo** quando não controla.
- **Ajuste ao risco:** Sharpe e variantes com risco de queda ou VaR. Em termos relativos, alfa e information ratio (veja [information ratio](../../macro-trading/conceitos/information-ratio.md)).
- **Style analysis** (estilo de Sharpe): regride os retornos do fundo em índices de estilo (Treasury, corporate, high yield) para criar um benchmark **sob medida** e separar estilo de seleção.

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), caps. 7 e 9.
