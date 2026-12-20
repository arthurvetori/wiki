---
type: Trading Rule
title: "O retorno médio se estima mal; a volatilidade, bem"
description: "O erro-padrão da média é σ/√T em anos: com 20% de volatilidade, mesmo 25 anos deixam ±4% ao ano de incerteza. A volatilidade se estima com precisão usando dados de alta frequência. Planeje com isso."
tags: [erro-padrao, retorno-esperado, volatilidade, estimacao]
x-wiki-asset-class: [estatistica]
x-wiki-trade-types: [teste-de-estrategia, comparacao-de-estrategias]
sources:
  - id: ross2009
    resource: ../../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# O retorno médio se estima mal; a volatilidade, bem

> **Regra:**
> 1. Reporte sempre o **intervalo de confiança** do retorno médio, não só o número.
> 2. Não confie em retornos médios de menos de uma década para decidir alocação.
> 3. Use dados de maior frequência para estimar **volatilidade e correlação** (que melhoram com mais observações), não para o retorno médio (que só melhora com mais **anos**).

## Por que funciona
`Var(X̄) = σ²/n` (Ross, 6.2). Para a média anual, n é o número de **anos**: dividir o mesmo período em dias não ajuda, porque o retorno médio diário tem variância proporcionalmente maior. Já a variância amostral tem erro que cai com o número de **observações**, e dados diários dão muito mais observações.[^ross]

## Exemplo
Volatilidade anual de 20%:
| Anos de dados | Erro-padrão do retorno médio anual | IC 95% |
|---|---|---|
| 5 | 8,9% | ±17,5% |
| 10 | 6,3% | ±12,4% |
| 25 | 4,0% | ±7,8% |

Com 5 anos de dados diários (≈ 1.260 observações), o erro relativo da volatilidade é cerca de 1/√(2·1260) ≈ 2%.

## Ressalvas
Com caudas grossas e agrupamento de volatilidade, o erro da volatilidade é maior que a fórmula normal indica, mas continua pequeno perto do da média. Em otimização de carteiras, o erro nos retornos esperados domina: veja [encolhimento](../modelagem/encolha-estimativas-ruidosas.md).

[^ross]: Ross (2009), seções 6.2–6.5 e 7.3.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Aplicação: testar se uma estratégia ganha dinheiro](../../trades/teste-de-estrategia.md), [Aplicação: comparar estratégias, gestores ou regimes](../../trades/comparacao-de-estrategias.md)
<!-- /trades:auto -->
