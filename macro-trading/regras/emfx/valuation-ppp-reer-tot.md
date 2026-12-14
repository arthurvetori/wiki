---
type: Trading Rule
title: "Valuation em FX: PPP é melhor que REER, e janela longa é melhor"
description: "Valuation sozinho não é operável em FX; PPP supera REER, janelas de 10 anos são melhores e ajustar o REER pelos termos de troca leva o IR a 0,4."
tags: [valuation, reer, ppp, termos-de-troca, ctot]
x-wiki-asset-class: [emfx]
x-wiki-trade-types: [fx-valor-relativo]
x-wiki-book-section: "4.6-4.7"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 4.6-4.7"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Valuation em FX: PPP é melhor que REER

> **Regra:** **valuation quase não gera alfa em FX** e não é operável como estratégia isolada. Se usar valuation: prefira **PPP** ao **REER**, use **janelas longas (10 anos)** e **ajuste o REER pelos termos de troca de commodities (CTOT)**. Use leituras **extremas** como filtro.

## Evidência
- Z-score do desvio do REER em relação à média móvel (10 anos), 4 mais baratas contra 4 mais caras, ajustado por vol: resultado **fraco**.
- PPP é melhor que REER em **todas** as janelas. Quanto maior a janela, melhor o IR.
- REER ajustado por CTOT: regressão de 5 anos do log do REER contra o CTOT, z-score dos resíduos em janela de 2 anos, 4 contra 4. **IR 0,4** (2008–2018). Melhora, mas continua pouco operável sozinho.

## Veja também
- [REER, PPP e termos de troca](../../conceitos/reer-ppp-termos-de-troca.md)

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [FX valor relativo (cross EM/EM)](../../trades/fx-valor-relativo.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seções 4.6–4.7.
