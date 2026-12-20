---
type: Trade Type
title: "Ratio spread e backspread"
description: "Compra e vende quantidades diferentes de opções do mesmo tipo (por exemplo, compra 1 ATM e vende 2 OTM). O backspread (mais compradas que vendidas) é comprado em vol; o ratio vertical, vendido."
tags: [ratio-spread, backspread, christmas-tree, vol]
x-wiki-asset-class: [opcoes-geral]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Ratio spread e backspread

**Montagem:**
- **Ratio vertical (vendido em vol):** +1 call ATM, −2 calls OTM. Ganha com o mercado parado ou subindo devagar. Perde num rali forte.
- **Backspread (comprado em vol):** −1 call ATM, +2 calls OTM. Ganha com movimento grande na direção das opções compradas.
- **Christmas tree:** a versão com três strikes.

**Por que usar (Natenberg, caps. 11 e 13):** expressa a mesma visão de vol que um straddle, mas com **mais margem de erro**. No exemplo do livro, entre um straddle vendido e um ratio spread com edge parecido, o ratio spread tolera erros bem maiores de preço (gamma) e de vol (vega). Veja [margem de erro define o tamanho](../regras/estrategias/margem-de-erro-define-tamanho.md).

**Escolha da direção:** monte o ratio do lado em que um movimento grande é **menos** provável, ou do lado em que o skew deixa as opções vendidas mais caras.

## Regras que usam este trade

<!-- regras:auto -->
* [A margem de erro define o tamanho da posição](../regras/estrategias/margem-de-erro-define-tamanho.md) - Entre spreads com edge parecido, escolha o que aguenta mais erro de preço e de vol. Straddles e strangles são os que têm menos margem. Posição pequena se a margem é pequena; grande só se a margem é grande.
* [Escolha como vai ajustar o delta antes de entrar](../regras/estrategias/plano-de-ajuste-de-delta.md) - Ajuste em intervalos fixos, por limite de delta, por 'feeling' ou não ajuste. Comprado em gamma, você ajusta contra a tendência; vendido, a favor. Combine a frequência de ajuste com o seu estilo.
* [Implícita baixa: procure vega positivo; implícita alta: vega negativo](../regras/estrategias/vega-pelo-nivel-de-vol.md) - Compare a vol implícita com a sua previsão. Abaixo dela, monte spreads comprados em vol (straddle, strangle, backspread, calendar, butterfly vendido); acima, os vendidos.
* [Para vender vol, prefira estruturas com perda limitada](../regras/estrategias/prefira-risco-limitado-ao-vender-vol.md) - Butterflies, condors e ratio spreads com asa comprada expressam a visão de vol vendida com perda máxima conhecida. Straddles e strangles vendidos a seco expõem a saltos sem limite.
<!-- /regras:auto -->
