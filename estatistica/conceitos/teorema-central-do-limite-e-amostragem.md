---
type: Concept
title: "Teorema central do limite e distribuições amostrais"
description: "Por que a média de muitas observações é aproximadamente normal, qual a variância da média amostral e da variância amostral, e quando a aproximação falha para retornos financeiros."
tags: [tcl, amostragem, media-amostral, erro-padrao, normal]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Teorema central do limite e distribuições amostrais

## Resultados (Ross, cap. 6)
- Média amostral: `E[X̄] = μ`, `Var(X̄) = σ²/n`. O **erro-padrão** cai com √n.
- **TCL:** a soma (ou média) de n variáveis IID com variância finita é aproximadamente normal para n grande, qualquer que seja a distribuição original.
- Exemplo 6.3a: 25.000 segurados com sinistro médio 320 e desvio 540; a chance de o total passar de 8,3 milhões é `P(Z > 3,51) ≈ 0,00023`.[^ross]
- Variância amostral `S² = Σ(Xᵢ−X̄)²/(n−1)` é não viesada; com dados normais, `(n−1)S²/σ² ~ χ²ₙ₋₁` e X̄ e S² são independentes.
- Amostra de população finita sem reposição: a variância da média tem o fator de correção `(N−n)/(N−1)`.

## Em trading
- **Erro-padrão do retorno médio:** com volatilidade anual de 20%, 10 anos de dados dão erro-padrão de 20%/√10 ≈ 6,3% ao ano para o retorno médio. Um prêmio de 5% ao ano não se distingue de zero ([regra](../regras/inferencia/retorno-medio-se-estima-mal.md)).
- **Agregação:** retornos mensais somam ~21 diários e ficam mais próximos da normal que os diários; é o TCL em ação.

## Quando falha
- **Variância infinita ou caudas muito grossas:** a convergência é lenta ou não ocorre (Mandelbrot propôs distribuições estáveis para preços).
- **Dependência:** com autocorrelação ou agrupamento de volatilidade, `Var(X̄) ≠ σ²/n`. Use erro-padrão de Newey-West ([regra](../regras/inferencia/corrija-o-erro-padrao-para-dependencia.md)).
- **Assimetria forte** (venda de opções): n precisa ser muito maior para a média ficar normal.

Implementação: `clt_prob_sum_exceeds` em [`estatistica.py`](../codigo/estatistica.py).

[^ross]: Ross (2009), seções 6.2–6.6, exemplo 6.3a.
