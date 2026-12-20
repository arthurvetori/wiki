---
type: Trade Type
title: "Calendar spread (e time butterfly)"
description: "Vende um vencimento e compra outro no mesmo strike. O long calendar ganha com o mercado parado e com alta da vol implícita longa; também opera a estrutura a termo."
tags: [calendar, estrutura-a-termo, vol-forward, time-butterfly]
x-wiki-asset-class: [opcoes-geral, opcoes-fx]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Calendar spread (e time butterfly)

**Montagem:** −1 opção curta, +1 opção longa, mesmo strike (ATM, em geral). Com strikes diferentes, é um **diagonal**.

| Long calendar | |
|---|---|
| Ganha com | mercado parado (a curta decai mais rápido); **alta da vol implícita** (a longa tem mais vega) |
| Perde com | movimento grande; queda da implícita |
| Gregas | −gamma, +vega, +theta |

**Regra de Natenberg (cap. 11):** long calendar com a implícita **baixa** e esperando alta; short calendar com a implícita **alta** e esperando queda.

**Valor relativo entre vencimentos:** a vol implícita do próprio calendar (a vol única que faz o spread valer o preço) mostra quais meses estão caros ou baratos. Comprar um calendar e vender o seguinte forma um **time butterfly**. Veja [estrutura a termo](../conceitos/estrutura-a-termo-vol.md).

**Cuidado:** juros e dividendos mudam o valor de calendars de prazos diferentes (Natenberg, cap. 11).

## Regras que usam este trade

<!-- regras:auto -->
* [Implícita baixa: procure vega positivo; implícita alta: vega negativo](../regras/estrategias/vega-pelo-nivel-de-vol.md) - Compare a vol implícita com a sua previsão. Abaixo dela, monte spreads comprados em vol (straddle, strangle, backspread, calendar, butterfly vendido); acima, os vendidos.
* [Pondere o vega pela estrutura a termo antes de somar](../regras/volatilidade/pondere-vega-pela-estrutura.md) - Vegas de vencimentos diferentes não se somam: a vol curta mexe mais que a longa. Converta todos para 'pontos do mês de referência' usando a sensibilidade de cada mês.
* [Preveja a vol combinando a vol recente com a média de longo prazo](../regras/volatilidade/previsao-mistura-recente-e-media.md) - A vol reverte à média e tem correlação serial. Para opções curtas, pese mais a vol recente; para longas, a média de longo prazo. Use a janela histórica mais próxima do prazo da opção.
* [Use a vol implícita dos calendars para achar meses caros e baratos](../regras/volatilidade/vol-implicita-do-calendario.md) - Calcule a vol forward (ou a vol única que zera cada calendar spread) entre vencimentos vizinhos. Meses fora da curva suavizada indicam calendars e time butterflies com vantagem.
<!-- /regras:auto -->
