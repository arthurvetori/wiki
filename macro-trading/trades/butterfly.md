---
type: Trade Type
title: "Butterfly (aposta na curvatura da curva)"
description: "Opera o miolo da curva contra as duas pontas (ex.: 2s5s10s), neutro em nível e, se bem pesado, também em inclinação. Ganha quando a curvatura volta para o valor justo."
tags: [curva, curvatura, butterfly, 2s5s10s, pca, valor-relativo]
x-wiki-asset-class: [em-rates]
sources:
  - id: litterman1991
    resource: ../fontes/litterman-scheinkman-1991-fatores-comuns.md
  - id: brooks2017
    resource: ../fontes/brooks-moskowitz-2017-yield-curve-premia.md
  - id: cme-curve
    resource: ../fontes/cme-yield-curve-spread-trades.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Butterfly (aposta na curvatura da curva)

**O que é:** três pernas: o **miolo** (*body*, ex.: 5 anos) contra as duas **pontas** (*wings*, ex.: 2 e 10 anos).
- **Receber o miolo e pagar as pontas** (*long the belly*) ganha quando o miolo fica barato demais e volta.
- **Pagar o miolo e receber as pontas** faz o contrário.

O valor da butterfly costuma ser medido como `2 × y(5a) − y(2a) − y(10a)`.

## Como pesar as pernas
| Peso | Neutro em | Problema |
|---|---|---|
| **50/50 em DV01** (metade do DV01 do miolo em cada ponta) | nível | ainda carrega inclinação |
| **Regressão** (pesos que minimizam a variância histórica) | nível e boa parte da inclinação | os pesos mudam com a amostra |
| **PCA** (pesos que zeram a exposição aos fatores 1 e 2) | [nível e inclinação](../conceitos/nivel-inclinacao-curvatura.md) | depende da estabilidade dos componentes |

## Quando usar
- Para **valor relativo**: o miolo se desviou do valor justo dado pelo nível e pela inclinação (resíduo de um PCA ou de um modelo de curva) e o desvio costuma reverter.
- Em torno do **ciclo**: o miolo costuma ser o trecho mais sensível às expectativas de política para 1–3 anos. Ele tende a liderar quando o mercado precifica um ciclo de cortes ou de altas.
- Brooks e Moskowitz (2017) acham que carry e momentum ajudam a explicar o prêmio da curvatura.

## Riscos
- O movimento esperado é pequeno. Custos de transação e de financiamento pesam mais que em outros trades de curva.
- O desvio pode persistir por motivos estruturais: oferta do Tesouro num vértice, demanda de fundos de pensão, índices.
- Os pesos de PCA ficam velhos depois de mudanças de regime.

## Regras que usam este trade

<!-- regras:auto -->
* [Carry, momentum e valor também funcionam na curva](../regras/curva/estilos-na-curva.md) - Os mesmos estilos usados em FX e ações (valor = juro real, momentum = tendência dos yields, carry = inclinação mais roll-down) explicam os prêmios de nível, inclinação e curvatura.
* [Pese trades de curva por beta, não só por DV01](../regras/curva/pese-curva-por-beta.md) - Um steepener neutro em DV01 ainda carrega beta ao nível dos juros, porque inclinação e nível andam juntos. Meça esse beta e ajuste os pesos (por regressão ou PCA) para apostar só na curva.
<!-- /regras:auto -->
