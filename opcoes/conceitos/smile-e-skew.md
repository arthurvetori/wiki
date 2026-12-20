---
type: Concept
title: "Smile e skew de volatilidade"
description: "Cada strike tem a sua vol implícita porque os retornos reais têm caudas gordas e vol que depende do preço. Formatos típicos, como modelar e como o skew se move (sticky strike, sticky delta)."
tags: [skew, smile, curtose, assimetria, sticky-strike, sticky-delta]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
  - id: clark2011
    resource: ../fontes/clark-2011-fx-option-pricing.md
  - id: wystup2006
    resource: ../fontes/wystup-2006-fx-options-structured-products.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Smile e skew de volatilidade

**Definição:** o gráfico da vol implícita por strike (ou por delta). Se o Black-Scholes valesse, seria uma reta horizontal. Na prática não é, porque:[^natenberg2015]
- Os retornos têm **curtose** (caudas gordas e muitos dias calmos): opções muito fora do dinheiro valem mais do que o modelo diz. Isso gera o **smile** (as duas pontas sobem).
- A vol **depende da direção** do preço: ações ficam mais voláteis quando caem (puts caras: **skew de investimento**), e muitas commodities, quando sobem (calls caras: **skew de demanda**). Isso gera a **inclinação** (assimetria).

## Formatos típicos

| Mercado | Formato | Leitura |
|---|---|---|
| Índices de ações | skew negativo forte | proteção contra queda é cara |
| Commodities agrícolas e energia | skew positivo | medo de alta (seca, choque de oferta) |
| FX G10 | smile mais simétrico, com risk reversal pequeno | caudas nos dois lados |
| FX de emergentes (USD/EM) | calls de USD caras | a moeda emergente desvaloriza em crises |

## Em FX: ATM, risk reversal e butterfly
O mercado cota o smile em três números por prazo e delta (25Δ e 10Δ):[^clark2011]
- **ATM:** o nível. Em geral é o straddle delta-neutral.
- **Risk reversal (RR):** `σ(call 25Δ) − σ(put 25Δ)`. É a **assimetria**.
- **Butterfly (BF):** `½[σ(call) + σ(put)] − σ(ATM)`. É a **curvatura** (curtose).

Aproximação: `σ_call ≈ ATM + BF + ½RR` e `σ_put ≈ ATM + BF − ½RR`. Clark alerta que o butterfly cotado é um **strangle de mercado** (uma única vol para os dois strikes), diferente do butterfly do smile. Ignorar isso gera erro em smiles muito assimétricos. Veja [convenções de FX](convencoes-fx.md).

## Como modelar o skew
1. **Ajuste paramétrico:** um polinômio na vol contra o strike (Natenberg) ou modelos como [SABR](../modelos/sabr.md), SVI e [vanna-volga](../modelos/vanna-volga.md).
2. **Eixo certo:** use moneyness `ln(K/F)` ou, melhor, desvios-padrão `ln(K/F)/(σ√T)`. Isso permite comparar prazos.
3. **Eixo y relativo:** expresse cada vol em relação à ATM (diferença ou razão).

## Como o skew se move quando o spot anda

| Hipótese | O que fica parado | Consequência para o delta | Modelo que gera |
|---|---|---|---|
| **Sticky strike** | a vol de cada **strike** | delta de Black-Scholes | [vol local](../modelos/volatilidade-local.md) (aproximadamente) |
| **Sticky delta / moneyness** | a vol de cada **delta**; o smile anda com o spot | delta ajustado pelo smile | [vol estocástica](../modelos/heston.md) |
| **Realidade** | entre os dois | — | [LSV](../modelos/lsv.md) |

Segundo Clark, nenhuma das duas hipóteses descreve o mercado de FX: a realidade fica no meio.[^clark2011] Veja [Com skew, delta neutro não é neutro](../regras/skew/delta-real-com-skew.md).

## O tempo também mexe no skew
Com o tempo passando, uma put fora do dinheiro fica **mais** fora do dinheiro em desvios-padrão e "sobe o skew". Sem ajuste, o skew parece ficar mais íngreme sozinho.[^natenberg2015]

[^natenberg2015]: Natenberg (2015), caps. 23 e 24.
[^clark2011]: Clark (2011), cap. 3 e seção 6.8.
