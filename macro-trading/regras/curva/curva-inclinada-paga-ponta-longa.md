---
type: Trading Rule
title: "Curva inclinada paga para ficar na ponta longa"
description: "Quanto mais inclinada a curva, maior o excesso de retorno esperado da ponta longa: o carry e o roll-down não são devolvidos pelo preço, em média. Mas o prêmio some em choques de inflação."
tags: [curva, carry, roll-down, term-premium, hipotese-das-expectativas, flattener]
x-wiki-asset-class: [em-rates]
x-wiki-trade-types: [receiver, duration-overweight, flattener]
sources:
  - id: campbell1991
    resource: ../../fontes/campbell-shiller-1991-yield-spreads.md
    title: "Campbell & Shiller (1991)"
  - id: cochrane2005
    resource: ../../fontes/cochrane-piazzesi-2005-bond-risk-premia.md
    title: "Cochrane & Piazzesi (2005)"
  - id: koijen2018
    resource: ../../fontes/koijen-et-al-2018-carry.md
    title: "Koijen, Moskowitz, Pedersen & Vrugt (2018)"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Curva inclinada paga para ficar na ponta longa

> **Regra:** use a inclinação (ou o carry mais roll-down) como sinal do **prêmio** da ponta longa. Com a curva muito inclinada, prefira **receber a ponta longa**, aumentar a duration ou, em formato neutro em DV01, montar um **flattener**, que ganha o carry da inclinação. Com a curva plana ou invertida, o prêmio esperado é baixo.

## Por que funciona
- A [hipótese das expectativas](../../conceitos/hipotese-das-expectativas.md) falha: quando a curva está inclinada, o juro longo tende a **cair** depois, e não a subir para compensar o carry.[^campbell1991]
- A inclinação embute um [prêmio de prazo](../../conceitos/term-premium.md) que **varia** no tempo e é maior em recessões, quando quem carrega duration exige mais.[^cochrane2005]
- O carry dos títulos prevê retornos tanto entre países (receba onde a curva é mais inclinada) quanto ao longo do tempo.[^koijen2018]

## Evidência
- Campbell e Shiller (1991): EUA no pós-guerra. Spread alto antecipa queda do juro longo.
- Cochrane e Piazzesi (2005): um fator de forwards prevê o excesso de retorno de 1 ano dos títulos de 1–5 anos, com R² de até ~43% (dentro da amostra).
- Koijen et al. (2018): carry prevê retornos em títulos globais e entre prazos de Treasuries.

## Como conciliar com o livro de Willer
O livro recomenda [steepeners](../em-rates/steepeners-e-flatteners.md) **antes do primeiro corte**, ou seja, apostar *contra* o carry da inclinação naquele momento. As duas ideias se encaixam:
- **Fora de pontos de virada**, o carry da inclinação tende a pagar (esta regra).
- **Perto de uma virada de ciclo**, a expectativa de cortes domina, e o bull steepening supera o carry (regra do livro).
- Willer também diz que [carry negativo não impede um receiver](../../conceitos/carry.md): curva invertida significa cortes à frente.

## Ressalvas
- A inclinação mistura expectativa de juros e prêmio. Com juros curtos excepcionalmente altos ou baixos, a reversão esperada à média domina e o sinal piora.
- Os resultados acadêmicos usam sobretudo Treasuries. Em EM, a ponta longa também carrega risco de crédito, de inflação e de liquidez.
- As estratégias de carry perdem juntas em recessões globais e em crises de liquidez.
- Previsibilidade dentro da amostra não é lucro fora dela. A evidência de valor econômico fora da amostra é mais fraca.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Receiver (receber juros)](../../trades/receiver.md), [Overweight em duration (EM rates)](../../trades/duration-overweight.md), [Flattener (aposta no achatamento da curva)](../../trades/flattener.md)
<!-- /trades:auto -->

[^campbell1991]: Campbell & Shiller (1991), *Review of Economic Studies* 58(3), 495–514.
[^cochrane2005]: Cochrane & Piazzesi (2005), *American Economic Review* 95(1), 138–160.
[^koijen2018]: Koijen, Moskowitz, Pedersen & Vrugt (2018), *Journal of Financial Economics* 127(2), 197–225.
