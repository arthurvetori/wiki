---
type: Trade Type
title: "Strangle"
description: "Put fora do dinheiro mais call fora do dinheiro. Mais barato que o straddle e com gamma mais concentrado nas pontas. Em FX, o 25Δ strangle mede a curvatura do smile."
tags: [strangle, vol, curtose, butterfly-fx]
x-wiki-asset-class: [opcoes-geral, opcoes-fx]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
  - id: wystup2006
    resource: ../fontes/wystup-2006-fx-options-structured-products.md
  - id: clark2011
    resource: ../fontes/clark-2011-fx-option-pricing.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Strangle

**Montagem:** put com strike abaixo e call com strike acima do spot, mesmo vencimento.

- **Comprado:** ganha com movimentos grandes. É mais barato que o straddle, mas precisa de um movimento maior.
- **Vendido:** coleta prêmio enquanto o preço fica entre os strikes. A perda é ilimitada fora deles.
- **Leitura de smile:** comprar strangles e vender straddles na proporção vega-neutra (o "dragonfly" de Natenberg) aposta só na **curtose**, ou seja, nas asas ficarem mais caras. Veja [Opere skew e curtose isolados](../regras/skew/opere-skew-e-curtose-isolados.md).
- **Em FX:** o **butterfly** cotado (25Δ ou 10Δ) é, na prática, um strangle de mercado. Veja [convenções de FX](../conceitos/convencoes-fx.md).

Compartilha a ressalva do [straddle](straddle.md): pouca margem de erro.

## Regras que usam este trade

<!-- regras:auto -->
* [A margem de erro define o tamanho da posição](../regras/estrategias/margem-de-erro-define-tamanho.md) - Entre spreads com edge parecido, escolha o que aguenta mais erro de preço e de vol. Straddles e strangles são os que têm menos margem. Posição pequena se a margem é pequena; grande só se a margem é grande.
* [Confira a convenção de delta e de ATM antes de ler ou cotar uma opção de FX](../regras/fx/confira-convencao-antes-de-cotar.md) - Pips ou premium-adjusted, spot ou forward, ATMF ou ATM DNS: cada par tem uma convenção. Usar a errada desloca o strike do 25Δ e o ATM, e a vol lida fica errada.
* [Escolha como vai ajustar o delta antes de entrar](../regras/estrategias/plano-de-ajuste-de-delta.md) - Ajuste em intervalos fixos, por limite de delta, por 'feeling' ou não ajuste. Comprado em gamma, você ajusta contra a tendência; vendido, a favor. Combine a frequência de ajuste com o seu estilo.
* [Implícita baixa: procure vega positivo; implícita alta: vega negativo](../regras/estrategias/vega-pelo-nivel-de-vol.md) - Compare a vol implícita com a sua previsão. Abaixo dela, monte spreads comprados em vol (straddle, strangle, backspread, calendar, butterfly vendido); acima, os vendidos.
* [No vencimento, só a vol realizada importa](../regras/volatilidade/realizada-decide-no-vencimento.md) - Quanto mais tempo a posição fica aberta com hedge de delta, mais o resultado depende da vol realizada e menos da implícita. Até o vencimento, a implícita só muda a marcação no meio do caminho.
* [Opere skew com risk reversal vega-neutro e curtose com dragonfly](../regras/skew/opere-skew-e-curtose-isolados.md) - Para apostar só na inclinação do smile, use risk reversals com pernas de mesmo vega e hedge de delta. Para apostar só nas asas, compre ou venda strangles contra straddles na proporção vega-neutra.
* [Opções são caras em média, mas o seguro às vezes paga](../regras/volatilidade/opcoes-caras-em-media.md) - Na maior parte do tempo, a vol implícita fica acima da realizada que vem depois: vender vol paga em média. Mas os poucos episódios em que a implícita fica muito abaixo geram perdas grandes.
* [Use o vanna-volga como regra de bolso, não como modelo](../regras/risco-de-modelo/vanna-volga-com-cuidado.md) - O vanna-volga ajusta o preço Black-Scholes pelo custo de hedgear vanna e volga com RR e BF. É rápido e intuitivo, mas assume que o RR não tem volga e o BF não tem vanna, e precisa de ajustes por produto.
<!-- /regras:auto -->
