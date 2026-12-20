---
type: Trading Rule
title: "O DVA faz o banco 'ganhar' quando o seu crédito piora: separe-o do desempenho"
description: "DVA aumenta quando o spread do próprio banco abre. Reconheça-o no preço (para fechar negócios), mas não o trate como lucro de gestão nem como capital, e saiba que é difícil de hedgear."
tags: [dva, risco-proprio, contabilidade, capital]
x-wiki-asset-class: [derivativos-geral]
x-wiki-trade-types: [hedge-de-cva]
x-wiki-book-section: "9.1"
sources:
  - id: hull2022
    resource: ../../fontes/hull-2022-options-futures-derivatives.md
    title: "Hull (2022), seção 9.1"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# O DVA faz o banco 'ganhar' quando o seu crédito piora: separe-o do desempenho

> **Regra:**
> - Use o DVA no **preço**: sem ele, as duas partes não chegam ao mesmo valor.
> - Mas **separe** o resultado de DVA na análise de desempenho: é um lucro que vem da piora do próprio crédito.
> - Não conte com ele como capital (os reguladores o excluem) nem espere hedgeá-lo bem: não dá para vender proteção sobre si mesmo.

## Por que funciona
Derivativos são de soma zero: o custo de default do banco para a contraparte é um benefício para o banco. Quando o crédito do banco piora, esse benefício cresce.[^hull2022]

## Exemplo do livro
Um swap sem colateral com taxa justa de 2,2%: sem DVA, X oferece 2,1% e Y pede 2,35%, e não há acordo. Com DVA, os dois valorizam igual.

## Ressalvas
- O benefício análogo na dívida (o **DVA2**) é um dos argumentos contra cobrar o custo médio de captação no FVA. Veja [FVA](../../xva/fva.md).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Hedge de CVA](../../trades/hedge-de-cva.md)
<!-- /trades:auto -->

[^hull2022]: Hull (2022), seção 9.1.
