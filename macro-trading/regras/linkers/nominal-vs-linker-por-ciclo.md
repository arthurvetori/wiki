---
type: Trading Rule
title: "Quando trocar nominal por linker"
description: "Prefira nominais em ciclos de corte e com os UST subindo; prefira linkers com commodities em alta, EMFX em queda e, em menor grau, em ciclos de alta."
tags: [linkers, nominal, ciclo, commodities, emfx, breakeven]
x-wiki-asset-class: [em-rates]
x-wiki-trade-types: [linker-breakeven]
x-wiki-book-section: "7.2"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 7.2"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Quando trocar nominal por linker

> **Regra (no miolo e na ponta longa da curva):**
> - **Prefira nominais:** em **ciclos de corte** (do último hike até perto do último corte) e em **ralis dos UST**.
> - **Prefira linkers:** em **bull market de commodities**, em **quedas de EMFX** e, em menor grau, em **ciclos de alta** (passe a ficar defensivo em linkers perto do **último corte**, sem ficar tempo demais).
> - O **melhor ambiente para linkers**: commodities subindo **sem** a moeda local se valorizar, ou EMFX enfraquecendo **sem** grande queda das commodities.

## Evidência (Brasil, Israel, México, África do Sul, Turquia, Chile; 2009–2018)
- Depois do **último hike**, o nominal rende muito mais (ajustado por duration).
- Depois do **último corte**, o resultado anda de lado por 120 dias e depois o nominal volta a render mais. Isso reflete a queda estrutural da inflação no período.
- O nominal contra o linker tem correlação forte com os UST (ambos medidos como desvio da média móvel de 200 dias). Motivos: a "busca por yield" em medos de deflação e o afrouxamento global puxado pelo Fed.
- **2016** (EMFX forte → breakevens menores) e **2018** (EMFX fraco → breakevens maiores): desde 2016, **o FX explica mais que as commodities**, porque afeta uma parte maior da cesta do CPI.
- Ponta curta dos linkers: é uma aposta nas próximas leituras de inflação (sazonalidade e carry de inflação). Ela fica fora desta regra.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Linkers e breakeven de inflação](../../trades/linker-breakeven.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 7.2.
