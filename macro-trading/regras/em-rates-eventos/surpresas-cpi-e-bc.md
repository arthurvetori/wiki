---
type: Trading Rule
title: "Surpresas de CPI e de BC continuam: siga o movimento do swap de 2 anos"
description: "Quando o swap local de 2 anos anda mais de 2 desvios-padrão num CPI ou numa reunião do BC, o movimento continua (~1 a 1,5 desvio-padrão em 20-25 dias). Escolha os países."
tags: [dados, cpi, copom, banco-central, surpresa, follow-through]
x-wiki-asset-class: [em-rates]
x-wiki-trade-types: [receiver, payer]
x-wiki-book-section: "8.1"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 8.1"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Surpresas de CPI e de BC continuam

> **Regra:** quando o **swap local de 2 anos** anda **mais de 2 desvios-padrão** no dia de um **CPI** ou de uma **reunião do BC**, **siga o movimento**. Ele costuma continuar nas semanas seguintes. Defina a surpresa pelo **preço do dia**, não pelo consenso.

## Evidência (mediana EM)
| Evento | Continuidade |
|---|---|
| CPI acima do esperado | +1,5 desvio-padrão em 20 dias úteis |
| CPI abaixo do esperado | −1 desvio-padrão em 25 dias |
| BC dovish | um pouco mais de −1,5 desvio-padrão em 25 dias |
| BC hawkish | pouco mais de +1 desvio-padrão em ~20 dias |

## Onde funciona (e onde evitar)
- **CPI alto:** México, Hungria, Rússia, Índia. **Evite Taiwan** (vai na direção errada).
- **CPI baixo:** Chile, Hungria, Peru, Turquia. **Evite China e Polônia**.
- **BC dovish:** Tailândia, Israel, Colômbia, Chile, Rep. Tcheca, Coreia.
- **BC hawkish:** Hungria, Indonésia, Rep. Tcheca, Tailândia. **Evite Argentina e Rússia** (os juros argentinos se comportam como crédito).
- A liquidez em dia de CPI pode ser limitada.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Receiver (receber juros)](../../trades/receiver.md), [Payer (pagar juros)](../../trades/payer.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 8.1.
