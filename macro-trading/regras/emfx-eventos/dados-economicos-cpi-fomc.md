---
type: Trading Rule
title: "Dados econômicos: siga CPI e FOMC, ignore o payroll"
description: "Surpresas hawkish de CPI, FOMC e ISM (swap de 2 anos dos EUA andando mais de 1 desvio-padrão) enfraquecem EMFX ~0,7-0,8% em 20 dias; o NFP não tem continuidade; dados chineses são menos confiáveis."
tags: [dados, nfp, cpi, fomc, ism, pmi-china, tsf]
x-wiki-asset-class: [emfx]
x-wiki-trade-types: [fx-direcional]
x-wiki-book-section: "5.7"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 5.7"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Dados econômicos: siga CPI e FOMC, ignore o payroll

> **Regra:** em EMFX, opere **dados globais**, não locais. Depois de uma **surpresa hawkish** no **CPI americano, no FOMC** ou (com menos confiança) no **ISM industrial**, venda EMFX: o movimento costuma continuar por ~20 dias (**−0,7 a −0,8%**). O **payroll (NFP)** não tem padrão. Ajuste conforme o foco atual do Fed (inflação ou atividade).

## Como definir surpresa
- Use o **preço do dia**, não o consenso da Bloomberg (que fica velho e tende a manter o status quo). Surpresa = o swap de **2 anos dos EUA** anda mais de **1 desvio-padrão** no dia. Para a China, use o **AUD**.

## Evidência (EUA 2003–2018; PMI chinês desde 2005; TSF desde 2009)
- CPI, FOMC e ISM têm continuidade. O ISM chega a **virar** a tendência anterior. Surpresas dovish têm efeito simétrico, porém menor, e o ISM dovish não tem continuidade.
- A partir do fim de 2018, o NFP passou a ter reversões frequentes já no dia seguinte.
- Dados chineses (PMI, TSF): pouco confiáveis no curto prazo.
- Risco: o trading algorítmico pode reduzir a continuidade com o tempo (alerta de Druckenmiller).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [FX direcional (EM contra USD)](../../trades/fx-direcional.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 5.7.
