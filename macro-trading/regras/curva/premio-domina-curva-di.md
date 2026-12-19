---
type: Trading Rule
title: "No Brasil, o prêmio domina a volatilidade da curva"
description: "Segundo o BCB, a maior parte da volatilidade das taxas de juros brasileiras vem do prêmio de risco, não das expectativas de Selic. Para operar a curva DI, monitore o prêmio, não só o Focus."
tags: [brasil, curva-di, term-premium, acm, focus, mercados-emergentes]
x-wiki-asset-class: [em-rates]
x-wiki-trade-types: [receiver, payer, steepener]
sources:
  - id: bcb-premio
    resource: ../../fontes/bcb-premio-risco-curva-di.md
    title: "BCB, RI dez/2022 e RPM jun/2025"
  - id: crump2018
    resource: ../../fontes/crump-eusepi-moench-2018-pesquisas.md
    title: "Crump, Eusepi & Moench (2018)"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# No Brasil, o prêmio domina a volatilidade da curva

> **Regra:** na curva DI, a maior parte do movimento dos vértices intermediários e longos é **prêmio de risco**, não mudança da Selic esperada. Antes de um [receiver](../../trades/receiver.md) ou [payer](../../trades/payer.md):
> 1. Decomponha o vértice: Selic média esperada (Focus ou modelo) contra a taxa DI.
> 2. Se o prêmio estiver **muito acima** da própria história e houver um catalisador (fiscal, BC, global), receba. Se estiver **comprimido**, a assimetria é ruim.
> 3. Em choques fiscais ou de credibilidade, espere a abertura sobretudo no **prêmio** e nos vértices longos, ou seja, steepening.

## Por que funciona
- Nas estimativas ACM do BCB, o prêmio é **quase sempre positivo** e **sobe em turbulências** (amostra 2007–2022).[^bcb-premio]
- No boxe de 2025 (dados diários de 2007 a abril de 2025), a maior parte da **volatilidade** do vértice de 5 anos veio do prêmio, não das expectativas.[^bcb-premio]
- Nos EUA também: medido por pesquisas, o prêmio explica a maior parte da variação dos yields.[^crump2018]

## Ressalvas
- O próprio BCB alerta que a estimação do prêmio tem problemas de convergência ("platôs" na verossimilhança). Use a direção, não o nível (veja [Confie na direção do prêmio de prazo](compare-modelos-de-term-premium.md)).
- A amostra começa em 2007 e tem poucos ciclos completos.
- O "prêmio" da curva DI inclui risco fiscal e de crédito soberano, além de prêmio de prazo puro.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Receiver (receber juros)](../../trades/receiver.md), [Payer (pagar juros)](../../trades/payer.md), [Steepener (aposta na inclinação da curva)](../../trades/steepener.md)
<!-- /trades:auto -->

[^bcb-premio]: Banco Central do Brasil, Relatório de Inflação (dez/2022) e Relatório de Política Monetária (jun/2025).
[^crump2018]: Crump, Eusepi & Moench (2018), FRBNY SR 775.
