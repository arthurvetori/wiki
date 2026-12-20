---
type: Concept
title: "Distribuições discretas: binomial, Poisson e hipergeométrica"
description: "Modelos para contagens: número de trades vencedores (binomial), número de eventos raros num período, como defaults ou saltos (Poisson), e amostragem sem reposição (hipergeométrica)."
tags: [binomial, poisson, hipergeometrica, contagens, eventos-raros]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Distribuições discretas: binomial, Poisson e hipergeométrica

| Distribuição | Quando usar | Média e variância | Em trading |
|---|---|---|---|
| **Bernoulli / binomial (n, p)** | n tentativas independentes com probabilidade p de sucesso | np, np(1−p) | número de trades vencedores; testar se a taxa de acerto é maior que 50% |
| **Poisson (λ)** | contagem de eventos raros e independentes num intervalo | λ, λ | defaults numa carteira de crédito, saltos de preço, ordens chegando num livro |
| **Hipergeométrica** | sorteio sem reposição de uma população finita | — | auditoria de amostras de trades; qualidade de dados |

**Fatos úteis (Ross, cap. 5):**
- Recursão binomial `P{i+1} = (n−i)/(i+1) · p/(1−p) · P{i}` (exemplo 5.1e, n = 6, p = 0,4).
- A Poisson aproxima a binomial com n grande e p pequeno (λ = np).
- Exemplo 5.2a: com média de 3 acidentes por semana, `P(pelo menos 1) = 1 − e⁻³ ≈ 0,95`.[^ross]
- O tempo entre eventos de um processo de Poisson é exponencial ([contínuas](distribuicoes-continuas.md)).

**Cuidado:** em mercados, eventos raros **não** são independentes: defaults e saltos chegam em grupos (crises). A Poisson subestima a chance de muitos eventos juntos; modelos com intensidade aleatória ou cópulas corrigem isso (ver [risco de crédito](../../derivativos/conceitos/risco-de-credito.md)).

Implementação: `binom_pmf_table` em [`estatistica.py`](../codigo/estatistica.py).

[^ross]: Ross (2009), seções 5.1–5.3.
