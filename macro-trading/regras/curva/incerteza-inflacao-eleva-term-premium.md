---
type: Trading Rule
title: "Credibilidade e incerteza de inflação definem o nível do prêmio"
description: "Onde a incerteza de inflação é alta (BC pouco crível, pouca independência), o prêmio de prazo é estruturalmente maior. Ganhos de credibilidade comprimem o prêmio e achatam a curva; perdas fazem bear steepening."
tags: [term-premium, inflacao, credibilidade, banco-central, bear-steepening, mercados-emergentes]
x-wiki-asset-class: [em-rates]
x-wiki-trade-types: [steepener, flattener, linker-breakeven, receiver]
sources:
  - id: wright2011
    resource: ../../fontes/wright-2011-incerteza-inflacao.md
    title: "Wright (2011)"
  - id: abrahams2016
    resource: ../../fontes/abrahams-et-al-2016-real-nominal.md
    title: "Abrahams, Adrian, Crump, Moench & Yu (2016)"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Credibilidade e incerteza de inflação definem o nível do prêmio

> **Regra:** trate a **credibilidade do banco central** como determinante do nível do prêmio de prazo.
> - **Ganho de credibilidade** (nova meta crível, independência formal, BC que surpreende do lado duro): o prêmio cai. Receba a ponta longa ou monte um [flattener](../../trades/flattener.md).
> - **Perda de credibilidade** (interferência política, meta abandonada, dominância fiscal): o prêmio sobe, sobretudo na ponta longa. Monte um [steepener](../../trades/steepener.md) e evite duration. Breakevens tendem a abrir.

## Por que funciona
- Em 10 países desenvolvidos, os prêmios de prazo caíram mais onde mudanças no regime monetário reduziram a **incerteza de inflação**.[^wright2011] A relação sobrevive à correção de viés de amostra pequena (Bauer, Rudebusch e Wu, 2014).
- No Reino Unido, o **prêmio de risco de inflação** caiu muito quando o Banco da Inglaterra adotou meta de inflação.[^abrahams2016]
- Em emergentes, um working paper recente do FMI (WP/26/58, até 137 países, 2000–2024) acha que mais independência do BC **comprime o prêmio de prazo** dos títulos em moeda local.

## Evidência no livro de Willer
- **Bear steepening** é o movimento típico quando o BC perde credibilidade. Veja [Steepeners e flatteners](../em-rates/steepeners-e-flatteners.md) e [regimes da curva](../../conceitos/regimes-da-curva.md).

## Ressalvas
- Mudanças de regime são raras, e a amostra de eventos é pequena.
- Credibilidade se perde mais rápido do que se ganha. A compressão do prêmio depois de um ganho de credibilidade leva anos, e a alta depois de uma perda pode ser imediata.
- Em EM, o efeito se mistura com o risco fiscal e com o prêmio de crédito. Veja [crédito e câmbio na curva local](../../fontes/chernov-creal-hordahl-2022-em-local.md).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Steepener (aposta na inclinação da curva)](../../trades/steepener.md), [Flattener (aposta no achatamento da curva)](../../trades/flattener.md), [Linkers e breakeven de inflação](../../trades/linker-breakeven.md), [Receiver (receber juros)](../../trades/receiver.md)
<!-- /trades:auto -->

[^wright2011]: Wright (2011), *American Economic Review* 101(4), 1514–1534.
[^abrahams2016]: Abrahams, Adrian, Crump, Moench & Yu (2016), *Journal of Monetary Economics* 84.
