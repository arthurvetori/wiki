---
type: Trade Type
title: "Condor"
description: "Como o butterfly, mas com os strikes do meio separados (+1, −1, −1, +1). Faixa de lucro mais larga e ganho máximo menor."
tags: [condor, iron-condor, vol-vendida, risco-limitado]
x-wiki-asset-class: [opcoes-geral]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Condor

**Montagem:** +1 K₁, −1 K₂, −1 K₃, +1 K₄. O **iron condor** é a versão com put spread vendido mais call spread vendido.

- **Comprado:** lucra se o preço termina entre K₂ e K₃. A perda é limitada ao débito.
- **Comparado ao butterfly:** a área de lucro é mais larga, o ganho máximo é menor e é menos sensível ao preço exato no vencimento.
- **Gregas:** vendido em vol (−vega, −gamma) dentro da faixa.

Mesmo uso do [butterfly](butterfly.md): vender vol com risco limitado (Natenberg, caps. 11 e 14).

## Regras que usam este trade

<!-- regras:auto -->
* [Implícita baixa: procure vega positivo; implícita alta: vega negativo](../regras/estrategias/vega-pelo-nivel-de-vol.md) - Compare a vol implícita com a sua previsão. Abaixo dela, monte spreads comprados em vol (straddle, strangle, backspread, calendar, butterfly vendido); acima, os vendidos.
* [Para vender vol, prefira estruturas com perda limitada](../regras/estrategias/prefira-risco-limitado-ao-vender-vol.md) - Butterflies, condors e ratio spreads com asa comprada expressam a visão de vol vendida com perda máxima conhecida. Straddles e strangles vendidos a seco expõem a saltos sem limite.
<!-- /regras:auto -->
