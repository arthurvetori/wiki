---
type: Concept
title: "Spread de crédito, ratings e probabilidade de default"
description: "O spread de crédito paga a perda esperada (probabilidade × severidade) mais um prêmio de risco e de liquidez. As probabilidades implícitas nos spreads são muito maiores que as históricas."
tags: [credito, spread, rating, default, recuperacao, perda-esperada]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Spread de crédito

## Componentes (cap. 13.1)
- **Rating:** opinião sobre a capacidade de pagar. Mede a probabilidade de default e, no longo prazo, a recuperação esperada.
- **Perda esperada** = probabilidade de default × **severidade** (1 − recuperação).
- **Matriz de transição:** probabilidades de migrar entre ratings em um ano.

## Implícito contra histórico (cap. 13.2.4)
Na forma mais simples, `spread ≈ p × (1 − R)`. No exemplo do livro, um título A com 50 bp de spread e recuperação de 10% implica cerca de **0,56%** de probabilidade de default ao ano. A taxa histórica da S&P para A em um ano era de ~**0,04%**, mais de 10× menor.[^martellini2003]

**Explicações:**
- **Liquidez.**
- **Ajuste ao risco:** as probabilidades implícitas são **ajustadas ao risco**, não reais. O default é mais provável em recessões, quando as carteiras perdem valor, e por isso o risco de default é **remunerado**.

É o paralelo, em crédito, da vol implícita acima da realizada. Veja [Opções são caras em média](../../opcoes/regras/volatilidade/opcoes-caras-em-media.md), a regra [O spread paga bem mais que a perda esperada](../regras/credito/spread-paga-mais-que-a-perda-esperada.md) e os [modelos de crédito](../modelos/modelos-de-credito.md).

## Contra o quê medir o spread
- **Spread sobre Treasury:** prêmio de crédito **total** (sistêmico + específico).
- **Spread sobre swap:** prêmio **específico** do emissor, contra uma referência sem ambiguidade de modelo. Os autores recomendam analisar corporates contra a curva de swap. Veja [Analise corporates contra a curva de swap](../regras/credito/analise-corporates-contra-swap.md).

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), caps. 8.2.2 e 13.
