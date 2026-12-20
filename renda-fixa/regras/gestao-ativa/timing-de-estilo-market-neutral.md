---
type: Trading Rule
title: "Faça timing entre Treasury, corporate e high yield de forma neutra ao mercado"
description: "Os retornos das classes de renda fixa são em parte previsíveis por variáveis econômicas. Uma estratégia que alterna entre Treasury, IG e HY mantendo exposição zero ao índice global isola o ganho do timing."
tags: [style-timing, alocacao-tatica, credito, high-yield]
x-wiki-asset-class: [renda-fixa]
x-wiki-trade-types: [indexacao]
x-wiki-book-section: "8.1.5"
sources:
  - id: martellini2003
    resource: ../../fontes/martellini-2003-fixed-income-securities.md
    title: "Martellini, Priaulet & Priaulet (2003), seção 8.1.5"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Faça timing entre Treasury, corporate e high yield de forma neutra ao mercado

> **Regra:** em vez de apostar no nível dos juros, faça **timing de estilo**: com um modelo econométrico de previsão (variáveis de juros, inclinação, spreads, ações), sobrepondere a classe com o melhor retorno esperado (Treasury, corporate IG ou high yield) e subpondere as outras, com **exposição zero** a um índice global de bonds.

## Por que funciona
- Há consenso empírico de que retornos esperados (e variâncias) são em parte previsíveis.
- Mesmo uma previsibilidade estatística **baixa** pode ter valor econômico (Kandel e Stambaugh, 1996, citados pelos autores).
- A versão **market-neutral** separa o ganho do timing do risco de mercado. É a evidência que os autores trazem de Amenc et al. (2002).[^martellini2003]

## Ressalvas
- Não verificamos aqui os números do estudo de Amenc et al. Os resultados são de um período específico (anos 1990) e sem custos.
- Modelos de previsão perdem força fora da amostra. Veja o debate em [previsibilidade do excesso de retorno](../../../macro-trading/conceitos/previsibilidade-excesso-retorno.md).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Indexação de carteira de bonds](../../trades/indexacao.md)
<!-- /trades:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), seção 8.1.5.
