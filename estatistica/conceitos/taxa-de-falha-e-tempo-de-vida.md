---
type: Concept
title: "Taxa de falha e tempo de vida (hazard)"
description: "A taxa de falha instantânea, a exponencial (taxa constante) e a Weibull (taxa crescente ou decrescente). Em finanças, a mesma matemática dá a intensidade de default e a duração de trades e de regimes."
tags: [hazard, taxa-de-falha, weibull, exponencial, sobrevivencia, default]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Taxa de falha e tempo de vida (hazard)

## Definições (Ross, cap. 14)
- **Taxa de falha (hazard):** `λ(t) = f(t)/(1 − F(t))`, a probabilidade instantânea de falhar em t dado que sobreviveu até t.
- **Sobrevivência:** `1 − F(t) = exp(−∫₀ᵗ λ(s)ds)`.
- **Exponencial:** λ constante, sem memória.
- **Weibull:** `λ(t) = αβt^{β−1}`; β > 1 taxa crescente (desgaste), β < 1 decrescente (mortalidade infantil).
- **Testes de vida:** com dados censurados (itens que ainda não falharam), o estimador de máxima verossimilhança da média exponencial é o tempo total de teste dividido pelo número de falhas.[^ross]

## Em finanças
- **Default:** a intensidade de default é uma taxa de falha; com λ constante, `P(sobreviver até t) = e^{−λt}` e `λ ≈ spread/(1 − recuperação)`, a ligação usada no apreçamento de [CDS](../../derivativos/trades/cds.md).
- **Duração de trades e de regimes:** quanto tempo um trade fica aberto até atingir o alvo ou o stop; quanto dura uma expansão econômica. Taxa crescente indica que o evento fica mais provável com o tempo; decrescente, que quem sobreviveu tende a sobreviver mais.
- **Censura:** trades ainda abertos no fim da amostra são dados censurados. Ignorá-los (ou tratá-los como encerrados) distorce a duração média.

[^ross]: Ross (2009), cap. 14.
