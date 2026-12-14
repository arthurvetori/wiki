---
type: Trading Rule
title: "Intervenção cambial: faça raramente ou faça grande"
description: "Intervenções grandes ou raras funcionam por cerca de 10 a 20 dias; opere a favor do BC, contra o índice EMFX ou contra o USD se o país dita o tom."
tags: [intervencao, brl, mxn, clp, cop, bcb, banxico]
x-wiki-asset-class: [emfx]
x-wiki-trade-types: [fx-valor-relativo, fx-direcional]
x-wiki-book-section: "5.2"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 5.2"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Intervenção cambial: faça raramente ou faça grande

> **Regra:** estude as intervenções **país a país**. Em países que intervêm **com frequência**, só as **grandes** funcionam. Em países que intervêm **raramente**, **opere a favor** da intervenção (contra o índice EMFX). Se o país é grande e está ditando o tom negativo de EMFX, opere **contra o USD**.

## Evidência por país (desempenho contra EMFX ajustado por vol)
| País | Venda de USD (defender a moeda) | Compra de USD (enfraquecer a moeda) |
|---|---|---|
| **Brasil** | Primeira ou maior que **US$ 2,5 bi/dia**: BRL **+2,5% em ~10 dias**. Pequenas: sem efeito | Acima de **US$ 2 bi**: BRL **−~3% em 20 dias** |
| **México** | Primeira intervenção: **+1,5% em ~10 dias**; as seguintes têm menos efeito | Funciona |
| **Chile** | Funciona por ~10 dias | Funciona |
| **Colômbia** | Sem padrão claro (usa opções de USD com gatilho na média de 20 dias) | Primeiras: **−~1% em 20 dias** |

- É **mais fácil comprar USD do que vender** USD escasso: as compras têm efeito mais forte e mais longo.
- **Gatilho:** no Brasil, ~1,5% de queda em 5 dias (já partindo de um nível fraco). No México, ~1% em mais de 15 dias.
- Fratzscher et al. (2017): só 61% das intervenções movem a moeda na direção certa no dia, mas 88% **suavizam** a tendência. Vender volatilidade no dia do evento pode dar lucro (não testado pelos autores).
- Intervenção esterilizada tem pouca chance de funcionar. A não esterilizada tem mais.

## Exemplo do livro
- A intervenção no **USD-CLP no fim de 2019** marcou o pico de USD-EM por várias semanas.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [FX valor relativo (cross EM/EM)](../../trades/fx-valor-relativo.md), [FX direcional (EM contra USD)](../../trades/fx-direcional.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 5.2.
