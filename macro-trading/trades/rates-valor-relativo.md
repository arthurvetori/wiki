---
type: Trade Type
title: "Valor relativo em juros (cross-country)"
description: "Cestas long-short de swaps entre países (receber uns, pagar outros) para tirar o fator global (UST)."
tags: [valor-relativo, juro-real, cesta, long-short]
x-wiki-asset-class: [em-rates]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Valor relativo em juros (cross-country)

**O que é:** **receber** os swaps de um grupo de países e **pagar** os de outro, tirando o fator global (UST) e diluindo o risco idiossincrático.

## Exemplos do livro
- Receber os 3 países com **maior juro real** e pagar os 3 com menor (swap de 5 anos, rebalanceado todo mês).
- Receber os **produtores de commodities** quando o mundo teme inflação por commodities.
- Receber as 5 curvas mais inclinadas do que deveriam e pagar as 5 mais planas.

## Regras que usam este trade

<!-- regras:auto -->
* [Carry, momentum e valor também funcionam na curva](../regras/curva/estilos-na-curva.md) - Os mesmos estilos usados em FX e ações (valor = juro real, momentum = tendência dos yields, carry = inclinação mais roll-down) explicam os prêmios de nível, inclinação e curvatura.
* [Commodities e inflação EM: receba juros nos produtores](../regras/em-rates/commodities-inflacao-em.md) - A inflação é global (o 1º componente explica 55-83%); nos produtores de commodities, commodities mais caras derrubam a inflação via câmbio. Commodities passam para o PPI, depois o CPI, depois o núcleo, depois a decisão do BC.
* [Valuation em juros: receba os maiores juros reais e pague os menores](../regras/em-rates/valuation-juro-real-term-premium.md) - Ranqueie os países pelo juro real absoluto (não relativo à própria história): receber os 3 maiores e pagar os 3 menores gera alfa; prêmio de prazo mais de 1 desvio-padrão acima da própria história é sinal para receber.
<!-- /regras:auto -->
