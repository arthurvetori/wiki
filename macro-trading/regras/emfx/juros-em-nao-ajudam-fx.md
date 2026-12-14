---
type: Trading Rule
title: "Juros EM não ajudam o FX: identifique as moedas EM de verdade"
description: "Em EMFX, diferencial de juros subindo não valoriza a moeda (ao contrário do G10); moedas com IR negativo nesse teste são as EM de verdade."
tags: [diferencial-de-juros, classificacao, g10]
x-wiki-asset-class: [emfx]
x-wiki-trade-types: [fx-direcional]
x-wiki-book-section: "4.2"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 4.2"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Juros EM não ajudam o FX

> **Regra:** **não compre** uma moeda EM só porque o BC dela ficou mais hawkish ou o diferencial de juros contra os EUA está abrindo. Isso funciona no G10, **não em EMFX**. Use esse teste para classificar uma moeda como EM ou G10.

## Evidência
- Estratégia com previsão perfeita do swap de 2 anos (comprar a moeda quando o spread contra os EUA sobe): no **G10**, o P&L sobe quase em linha reta. Em **EMFX**, cai devagar e sem parar, e cai mais nas moedas de alta volatilidade.
- Mesmo em cruzamentos de valor relativo (sem direção de USD), o resultado em EMFX fica **de lado**. Ciclos de corte de juros atraem fluxo para bonds, e isso valoriza a moeda.

## Moedas EM "de verdade" (IR negativo no teste)
- **Latam:** BRL, MXN, COP, PEN (o CLP se comporta como G10).
- **CEEMEA:** TRY, RUB, ZAR, HUF (PLN, CZK e ILS se comportam como G10).
- **Ásia:** a maioria se comporta como G10. As exceções são o TWD e, em menor grau, o SGD.

## Implicação
- Num país com moeda EM "de verdade", **não é coerente** estar otimista com os juros e pessimista com o câmbio: juros e USD-EMFX andam juntos (veja [FX como restrição dos BCs](../em-rates/fx-restringe-bc-em.md)).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [FX direcional (EM contra USD)](../../trades/fx-direcional.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 4.2.
