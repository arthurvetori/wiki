---
type: Concept
title: "Testes de aderência e de independência"
description: "Testar se os dados seguem uma distribuição (qui-quadrado, Kolmogorov-Smirnov) e se duas classificações são independentes (tabelas de contingência). Em trading: os retornos são normais? O sinal é independente do resultado?"
tags: [aderencia, qui-quadrado, kolmogorov-smirnov, contingencia, independencia, normalidade]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Testes de aderência e de independência

## Qui-quadrado de aderência (Ross, 11.2–11.3)
Agrupe os dados em k classes; compare contagens observadas Nᵢ com as esperadas npᵢ:
`T = Σ (Nᵢ − npᵢ)²/(npᵢ)` ~ χ² com k−1 graus de liberdade (menos um grau por parâmetro estimado dos dados).

Exemplo 11.2a: 1.251 mortes de pessoas famosas por mês em relação ao aniversário; T = 17,19 com 11 graus, p-valor ≈ 0,10. Sugestivo, não conclusivo; o livro mostra que agrupar em menos classes dá um teste mais poderoso.[^ross]

## Kolmogorov-Smirnov (11.6)
Usa a maior distância entre a distribuição empírica e a teórica. Não precisa agrupar. Para normalidade com média e variância estimadas, use a versão de Lilliefors ou o teste de Jarque-Bera (assimetria e curtose).

## Tabelas de contingência (11.4–11.5)
Testa se duas classificações são independentes: `T = Σ (Nᵢⱼ − eᵢⱼ)²/eᵢⱼ`, com eᵢⱼ = (total da linha × total da coluna)/n e (r−1)(c−1) graus.

## Em trading
- **Normalidade dos retornos:** com amostras grandes, o teste quase sempre rejeita; o útil é ver **onde** (caudas) e quanto ([fatos estilizados](fatos-estilizados-dos-retornos.md)).
- **Sinal × resultado:** tabela 2×2 de "sinal comprado/vendido" × "retorno positivo/negativo" testa se o sinal tem informação.
- **Calibração de modelos de risco:** se o VaR de 99% é exceedido em 1% dos dias, as exceções devem ser independentes no tempo (teste de Kupiec e de Christoffersen).

Implementação: `chi2_goodness_of_fit` em [`estatistica.py`](../codigo/estatistica.py).

[^ross]: Ross (2009), cap. 11, exemplo 11.2a.
