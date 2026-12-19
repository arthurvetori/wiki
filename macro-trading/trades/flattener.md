---
type: Trade Type
title: "Flattener (aposta no achatamento da curva)"
description: "Paga a ponta curta e recebe a longa (neutro em DV01); ganha quando a curva achata. É o payer para medrosos indo para o primeiro hike."
tags: [curva, 2s10s, 1s2s, dv01]
x-wiki-asset-class: [em-rates]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Flattener (aposta no achatamento da curva)

**O que é:** **paga a ponta curta** e **recebe a longa**, neutro em DV01. Ganha quando a curva **achata**.

## Quando usar (segundo o livro)
- 2s10s indo para o **primeiro hike**. Funciona melhor se os UST também estiverem se valorizando.
- 1s2s: **depois do último hike** (sobra pouco DV01 no swap de 1 ano até o primeiro corte, que vem em média ~10 meses depois).

## Riscos
- Funciona pior que o steepener (pelo mesmo motivo que o payer funciona pior que o receiver).

## O que dizem outras fontes
- **Carry a favor:** com a curva inclinada, o flattener (receber o longo, pagar o curto, neutro em DV01) tem **carry e roll-down positivos**. A literatura acadêmica mostra que esse carry tende a pagar em média ([Curva inclinada paga para ficar na ponta longa](../regras/curva/curva-inclinada-paga-ponta-longa.md)). Fora das viradas de ciclo, o flattener é o "trade de carregamento" da curva.
- **Montagem:** com futuros, em preço, o flattener **vende** o vencimento curto e **compra** o longo ([CME](../fontes/cme-yield-curve-spread-trades.md)). Confira o beta ao nível: veja [Pese trades de curva por beta](../regras/curva/pese-curva-por-beta.md).
- **Riscos extras:** bear steepening por perda de credibilidade do BC ou alta do [prêmio de prazo](../conceitos/term-premium.md) global. Veja [regimes da curva](../conceitos/regimes-da-curva.md).

## Regras que usam este trade

<!-- regras:auto -->
* [Carry, momentum e valor também funcionam na curva](../regras/curva/estilos-na-curva.md) - Os mesmos estilos usados em FX e ações (valor = juro real, momentum = tendência dos yields, carry = inclinação mais roll-down) explicam os prêmios de nível, inclinação e curvatura.
* [Credibilidade e incerteza de inflação definem o nível do prêmio](../regras/curva/incerteza-inflacao-eleva-term-premium.md) - Onde a incerteza de inflação é alta (BC pouco crível, pouca independência), o prêmio de prazo é estruturalmente maior. Ganhos de credibilidade comprimem o prêmio e achatam a curva; perdas fazem bear steepening.
* [Curva inclinada paga para ficar na ponta longa](../regras/curva/curva-inclinada-paga-ponta-longa.md) - Quanto mais inclinada a curva, maior o excesso de retorno esperado da ponta longa: o carry e o roll-down não são devolvidos pelo preço, em média. Mas o prêmio some em choques de inflação.
* [Nível e inclinação são os preditores robustos do prêmio](../regras/curva/preditores-robustos-nivel-inclinacao.md) - Para estimar o retorno extra esperado da duration, fique com sinais simples: inclinação da curva e nível do yield em relação à inflação de tendência. Modelos de muitos fatores costumam ser ilusão estatística.
* [Pese trades de curva por beta, não só por DV01](../regras/curva/pese-curva-por-beta.md) - Um steepener neutro em DV01 ainda carrega beta ao nível dos juros, porque inclinação e nível andam juntos. Meça esse beta e ajuste os pesos (por regressão ou PCA) para apostar só na curva.
* [Steepeners são receivers para medrosos; flatteners são payers para medrosos](../regras/em-rates/steepeners-e-flatteners.md) - O 2s10s abre (steepening) a partir de alguns meses antes do primeiro corte e fecha (flattening) indo para o primeiro hike; o 1s2s faz o contrário. Investidores limitados por caixa devem usar a ponta longa.
<!-- /regras:auto -->
