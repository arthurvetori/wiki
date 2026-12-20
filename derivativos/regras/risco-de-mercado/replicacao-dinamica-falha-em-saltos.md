---
type: Trading Rule
title: "Replicação dinâmica falha em saltos: portfolio insurance em 1987"
description: "Criar puts sintéticas vendendo ações ou futuros quando o mercado cai funciona em mercados contínuos e quebra em quedas abruptas, quando todos tentam vender ao mesmo tempo. Para proteção contra cauda, compre opções."
tags: [portfolio-insurance, replicacao-dinamica, saltos, liquidez, 1987]
x-wiki-asset-class: [derivativos-geral]
x-wiki-trade-types: [hedge-de-beta]
x-wiki-book-section: "19"
sources:
  - id: hull2022
    resource: ../../fontes/hull-2022-options-futures-derivatives.md
    title: "Hull (2022), seção 19"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Replicação dinâmica falha em saltos: portfolio insurance em 1987

> **Regra:** proteção contra cauda deve ser **comprada** (puts reais, com risco de contraparte e de crédito conhecidos), não **replicada** dinamicamente, sobretudo em posições grandes ou mercados ilíquidos.

## Evidência (Hull)
Na segunda-feira de 19 de outubro de 1987, o Dow despencou. Os gestores de *portfolio insurance* não conseguiram vender ações nem futuros rápido o bastante, e a proteção falhou quando era necessária. O fluxo de venda de muitos fazendo a mesma estratégia pode ter piorado a queda.[^hull2022]

## Por que funciona
A replicação supõe negociação **contínua** e sem impacto de preço. Em saltos, o hedge chega tarde e mais caro.

## Ressalvas
- Puts compradas são caras em média: veja [Opções são caras em média](../../../opcoes/regras/volatilidade/opcoes-caras-em-media.md).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Hedge e ajuste de beta com futuros de índice](../../trades/hedge-de-beta.md)
<!-- /trades:auto -->

[^hull2022]: Hull (2022), seção 19.
