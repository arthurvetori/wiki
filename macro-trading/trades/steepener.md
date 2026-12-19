---
type: Trade Type
title: "Steepener (aposta na inclinação da curva)"
description: "Recebe a ponta curta e paga a longa (neutro em DV01); ganha quando a curva inclina. É o receiver para medrosos nos ciclos de corte."
tags: [curva, 2s10s, 2s5s, dv01]
x-wiki-asset-class: [em-rates]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Steepener (aposta na inclinação da curva)

**O que é:** **recebe a ponta curta** (por exemplo, 2 anos) e **paga a longa** (por exemplo, 10 anos), em proporção **neutra em DV01**. Ganha quando a curva **inclina** (o spread 2s10s aumenta).

## Quando usar (segundo o livro)
- 2s10s (2s5s no Brasil): começa alguns meses **antes do primeiro corte**.
- 1s2s: **depois do último corte** (o swap de 1 ano rola rápido, então é preciso rebalancear).
- Depois de **desastres naturais** (2s5s, cerca de 10 bp em 40 dias).
- Melhor combinação: ciclo local de corte e UST se desvalorizando.

## Vantagens sobre o receiver
- Sharpe maior e carry menos negativo. Em EM, a aversão a risco **inclina** a curva, o que protege a posição.

## Riscos
- Uma alta de emergência **achata** a curva com força. Bear flattening.

## O que dizem outras fontes
- **Montagem:** com futuros, em preço, o steepener **compra** o vencimento curto e **vende** o longo, numa razão de contratos neutra em DV01 ([CME](../fontes/cme-yield-curve-spread-trades.md)). Neutro em DV01 não quer dizer neutro em nível: veja [Pese trades de curva por beta](../regras/curva/pese-curva-por-beta.md).
- **Custo de carry:** contra uma curva inclinada, o steepener tem **carry negativo**, e a evidência acadêmica diz que esse carry, em média, não é devolvido pelo preço ([hipótese das expectativas](../conceitos/hipotese-das-expectativas.md)). Por isso o steepener é um trade de **virada de ciclo**, não de carregamento.
- **Gatilhos:** curva [invertida](../conceitos/curva-e-recessao.md) e spread forward curto negativo (cortes à frente), ou alta do [prêmio de prazo](../conceitos/term-premium.md) dos EUA, que tende a produzir bear steepening em EM.
- **Regimes:** veja [bull/bear steepening e flattening](../conceitos/regimes-da-curva.md).

## Regras que usam este trade

<!-- regras:auto -->
* [Alta do prêmio de prazo dos EUA inclina as curvas EM](../regras/curva/term-premium-eua-inclina-curvas-em.md) - Choques de juros dos EUA chegam aos emergentes sobretudo pelo prêmio de prazo, o que pesa mais na ponta longa local. Alta de UST puxada por prêmio e dólar forte é o pior cenário para receivers longos em EM.
* [Carry, momentum e valor também funcionam na curva](../regras/curva/estilos-na-curva.md) - Os mesmos estilos usados em FX e ações (valor = juro real, momentum = tendência dos yields, carry = inclinação mais roll-down) explicam os prêmios de nível, inclinação e curvatura.
* [Credibilidade e incerteza de inflação definem o nível do prêmio](../regras/curva/incerteza-inflacao-eleva-term-premium.md) - Onde a incerteza de inflação é alta (BC pouco crível, pouca independência), o prêmio de prazo é estruturalmente maior. Ganhos de credibilidade comprimem o prêmio e achatam a curva; perdas fazem bear steepening.
* [Derivativos: armas de alfa em massa](../regras/portfolio/derivativos-alfa.md) - Use swaps (IRS, ND-IRS), CDS e total return swaps para operar a ponta curta, a curva e os spreads de asset swap, separar a visão de juros da de câmbio e reduzir impostos e custos.
* [Desastres naturais: receba no curto prazo e pague o rali](../regras/em-rates-eventos/desastres-naturais.md) - Depois de um desastre de mais de 1% do PIB, o swap de 2 anos cai (receiver curto, ~20 dias) e depois volta; a curva abre (2s5s, ~10 bp em 40 dias).
* [Inversão da curva antecipa cortes: prepare o steepener](../regras/curva/inversao-antecipa-cortes.md) - Quando o 10y-3m ou o spread forward de curto prazo fica negativo, o mercado já precifica cortes e a recessão fica mais provável. É a janela para montar steepeners e receivers curtos.
* [No Brasil, o prêmio domina a volatilidade da curva](../regras/curva/premio-domina-curva-di.md) - Segundo o BCB, a maior parte da volatilidade das taxas de juros brasileiras vem do prêmio de risco, não das expectativas de Selic. Para operar a curva DI, monitore o prêmio, não só o Focus.
* [Pese trades de curva por beta, não só por DV01](../regras/curva/pese-curva-por-beta.md) - Um steepener neutro em DV01 ainda carrega beta ao nível dos juros, porque inclinação e nível andam juntos. Meça esse beta e ajuste os pesos (por regressão ou PCA) para apostar só na curva.
* [Steepeners são receivers para medrosos; flatteners são payers para medrosos](../regras/em-rates/steepeners-e-flatteners.md) - O 2s10s abre (steepening) a partir de alguns meses antes do primeiro corte e fecha (flattening) indo para o primeiro hike; o 1s2s faz o contrário. Investidores limitados por caixa devem usar a ponta longa.
<!-- /regras:auto -->
