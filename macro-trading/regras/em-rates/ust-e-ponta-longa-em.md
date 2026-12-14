---
type: Trading Rule
title: "Treasuries e a ponta longa EM: dois regimes"
description: "Numa venda violenta de UST, pague todas as pontas longas EM. Em regime calmo, mantenha os receivers locais e use UST pagos como hedge, mas só com EMFX estável."
tags: [ust, ponta-longa, hedge, texas-hedge, mexico, taper]
x-wiki-asset-class: [em-rates]
x-wiki-trade-types: [payer, receiver, hedge-ust]
x-wiki-book-section: "6.17"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 6.17"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Treasuries e a ponta longa EM: dois regimes

> **Regra:**
> - **Regime violento** (vendas fortes de UST, em geral perto do último corte ou do primeiro hike do Fed): **pague todas as pontas longas EM**, independentemente da visão sobre o BC local. Receivers na ponta curta também costumam falhar (o câmbio enfraquece e a inflação preocupa).
> - **Regime calmo:** **mantenha** os receivers sustentados pelo ciclo local e use **UST pagos como hedge** da ponta longa EM. O hedge funciona quando **EMFX está estável ou se valorizando**. Uma visão pessimista para os UST favorece steepeners.
> - Quando os fatores locais e externos **se alinham**, entre com tudo.

## Exemplo do livro: o México no taper (2013)
- No início de 2013, o swap de 10 anos mexicano caiu de quase 6% para menos de 5,1% (G3 dovish, MXN forte, Banxico cortando 50 bp em março). O posicionamento ficou **lotado em receivers**.
- **03/05/2013:** um NFP forte marcou o fundo dos juros americanos (que durou até meados de 2015). O swap de 10 anos dos EUA foi de 1,80% a **3,18%** (05/09/2013) com Bernanke sinalizando o taper.
- Quem fez hedge com UST pagos sofreu: o USD-MXN foi de ~12,00 para **13,50**, e um MXN mais fraco **abre o spread** México–EUA. Os UST pagos viraram um **"Texas hedge"**, um hedge que **aumenta** o risco.
- **05/09/2013:** pico dos juros americanos **e** retomada dos cortes do Banxico. Fatores locais e externos alinhados: os juros mexicanos voltaram a 6,2% em meados de outubro.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Payer (pagar juros)](../../trades/payer.md), [Receiver (receber juros)](../../trades/receiver.md), [Hedge com Treasuries pagos](../../trades/hedge-ust.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 6.17.
