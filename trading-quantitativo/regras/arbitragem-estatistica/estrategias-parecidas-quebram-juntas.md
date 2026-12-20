---
type: Trading Rule
title: "Estratégias parecidas quebram juntas: limite alavancagem antes da crise"
description: "Em agosto de 2007, carteiras quant market-neutral perderam muito em poucos dias porque um grande fundo liquidou posições parecidas. Alavancagem e crowding transformam um risco pequeno em perda grande."
tags: [crowding, agosto-2007, alavancagem, liquidez, market-neutral]
x-wiki-asset-class: [quant-acoes]
x-wiki-trade-types: [stat-arb-residual, reversao-curto-prazo, multifator, pares]
sources:
  - id: arbest
    resource: ../../fontes/arbitragem-estatistica-e-microestrutura.md
    title: "Referências de arbitragem estatística e microestrutura"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Estratégias parecidas quebram juntas: limite alavancagem antes da crise

> **Regra:**
> 1. Assuma que outros gestores têm carteiras parecidas com a sua.
> 2. Defina a alavancagem máxima pelo cenário de **liquidação forçada** de estratégias semelhantes, não pela volatilidade histórica.
> 3. Tenha um plano de desalavancagem gradual que não dependa de vender tudo no pior dia.

## Por que funciona
Estratégias market-neutral parecem ter pouco risco porque as pernas se compensam. Quando um participante grande vende tudo, as duas pernas andam contra ao mesmo tempo, e os outros, alavancados, são obrigados a vender também.

## Evidência
Khandani e Lo (2011): as perdas começaram com liquidações rápidas em 1º e 6 de agosto de 2007 e se espalharam para estratégias parecidas por stops e desalavancagem; uma estratégia de reversão simulada perdeu na semana de 6 de agosto, mas lucrou antes e depois, sinal de retirada de capital de market making.[^kl2011]

## Ressalvas
Grande parte das perdas se recuperou em poucos dias; quem não foi forçado a vender perdeu menos. A regra é sobre sobreviver à liquidação, não sobre prever quando ela vem.

[^kl2011]: Khandani e Lo (2011), *Journal of Financial Markets* 14(1).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Arbitragem estatística por resíduos (PCA ou ETFs)](../../trades/stat-arb-residual.md), [Reversão de curto prazo](../../trades/reversao-curto-prazo.md), [Carteira multifator (valor + momentum + carry + qualidade)](../../trades/multifator.md), [Pairs trading](../../trades/pares.md)
<!-- /trades:auto -->
