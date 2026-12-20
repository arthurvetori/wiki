---
type: Trade Type
title: "Straddle"
description: "Call e put no mesmo strike (em geral ATM). Comprado: aposta em vol realizada acima da implícita; vendido: o contrário. É a exposição mais pura a gamma e vega."
tags: [straddle, vol, gamma, vega]
x-wiki-asset-class: [opcoes-geral, opcoes-fx]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
  - id: wystup2006
    resource: ../fontes/wystup-2006-fx-options-structured-products.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Straddle

**Montagem:** compra (ou venda) de call **e** put com o mesmo strike e vencimento. Em FX, o ATM padrão é o straddle delta-neutral.

| | Comprado | Vendido |
|---|---|---|
| Ganha com | movimento grande; alta da vol implícita | mercado parado; queda da vol implícita |
| Gregas | +gamma, +vega, −theta | −gamma, −vega, +theta |
| Perda máxima | prêmio pago | ilimitada |

**Quando (Natenberg, cap. 11):** comprado quando a implícita está **baixa** em relação à sua previsão; vendido quando está **alta**.

**Ressalva central:** Natenberg alerta que straddles e strangles são os spreads **mais arriscados**, comprados ou vendidos. Quem compra sangra theta todo dia se o mercado não anda; quem vende fica exposto a saltos. Eles oferecem a **menor margem de erro**. Muitas vezes, um [ratio spread](ratio-spread.md) ou um [butterfly](butterfly.md) expressa a mesma visão com mais folga.

## Regras que usam este trade

<!-- regras:auto -->
* [A margem de erro define o tamanho da posição](../regras/estrategias/margem-de-erro-define-tamanho.md) - Entre spreads com edge parecido, escolha o que aguenta mais erro de preço e de vol. Straddles e strangles são os que têm menos margem. Posição pequena se a margem é pequena; grande só se a margem é grande.
* [Com skew, delta neutro não é neutro](../regras/skew/delta-real-com-skew.md) - Se a vol sobe quando o preço cai (ações), um straddle 'delta-neutro' na verdade está vendido em delta; em commodities com skew de demanda, comprado. Ajuste o delta pela dinâmica do skew.
* [Confira a convenção de delta e de ATM antes de ler ou cotar uma opção de FX](../regras/fx/confira-convencao-antes-de-cotar.md) - Pips ou premium-adjusted, spot ou forward, ATMF ou ATM DNS: cada par tem uma convenção. Usar a errada desloca o strike do 25Δ e o ATM, e a vol lida fica errada.
* [Escolha como vai ajustar o delta antes de entrar](../regras/estrategias/plano-de-ajuste-de-delta.md) - Ajuste em intervalos fixos, por limite de delta, por 'feeling' ou não ajuste. Comprado em gamma, você ajusta contra a tendência; vendido, a favor. Combine a frequência de ajuste com o seu estilo.
* [Escolha explicitamente a dinâmica do smile (sticky strike, delta ou mista)](../regras/skew/escolha-a-dinamica-do-smile.md) - Risco, P&L explicado e hedge dependem de como o smile se move com o spot. Defina a hipótese, meça-a nos dados e use um modelo coerente com ela.
* [Implícita baixa: procure vega positivo; implícita alta: vega negativo](../regras/estrategias/vega-pelo-nivel-de-vol.md) - Compare a vol implícita com a sua previsão. Abaixo dela, monte spreads comprados em vol (straddle, strangle, backspread, calendar, butterfly vendido); acima, os vendidos.
* [No vencimento, só a vol realizada importa](../regras/volatilidade/realizada-decide-no-vencimento.md) - Quanto mais tempo a posição fica aberta com hedge de delta, mais o resultado depende da vol realizada e menos da implícita. Até o vencimento, a implícita só muda a marcação no meio do caminho.
* [Opere skew com risk reversal vega-neutro e curtose com dragonfly](../regras/skew/opere-skew-e-curtose-isolados.md) - Para apostar só na inclinação do smile, use risk reversals com pernas de mesmo vega e hedge de delta. Para apostar só nas asas, compre ou venda strangles contra straddles na proporção vega-neutra.
* [Opções são caras em média, mas o seguro às vezes paga](../regras/volatilidade/opcoes-caras-em-media.md) - Na maior parte do tempo, a vol implícita fica acima da realizada que vem depois: vender vol paga em média. Mas os poucos episódios em que a implícita fica muito abaixo geram perdas grandes.
* [Para vender vol, prefira estruturas com perda limitada](../regras/estrategias/prefira-risco-limitado-ao-vender-vol.md) - Butterflies, condors e ratio spreads com asa comprada expressam a visão de vol vendida com perda máxima conhecida. Straddles e strangles vendidos a seco expõem a saltos sem limite.
* [Preveja a vol combinando a vol recente com a média de longo prazo](../regras/volatilidade/previsao-mistura-recente-e-media.md) - A vol reverte à média e tem correlação serial. Para opções curtas, pese mais a vol recente; para longas, a média de longo prazo. Use a janela histórica mais próxima do prazo da opção.
<!-- /regras:auto -->
