---
type: Trading Rule
title: "Otimista com Treasuries: juros EM superam crédito EM"
description: "Juros locais EM têm beta positivo aos Treasuries e o crédito EM (em spread) tem beta negativo; alinhe a duration EM à visão de juros americanos."
tags: [duration, ust, credito, beta]
x-wiki-asset-class: [em-rates, em-credit]
x-wiki-trade-types: [duration-overweight, receiver]
x-wiki-book-section: "2.4"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 2.4"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Otimista com Treasuries: juros EM superam crédito EM

> **Regra:** quando estiver **otimista com os Treasuries** (espera queda de juros nos EUA), aumente a **duration em juros locais EM** e reduza o crédito EM (com hedge de juros americanos). Quando esperar **alta** dos juros americanos, prefira **crédito externo** (com hedge da parte de juros) a dívida local, reduza duration e considere hedge cambial.

## Por que funciona
- No nível do índice, juros locais EM são o **único** ativo EM com beta consistentemente **positivo** ao retorno dos UST. Eles se comportam como um ativo "livre de risco".
- O spread de crédito EM tem beta **negativo** aos UST. Juros americanos sobem em períodos de crescimento forte, e isso comprime spreads.

## Sinais adicionais
- **Grandes vendas de UST acontecem em dois pontos do ciclo do Fed:** perto do **último corte** e perto da **primeira alta** (de 1994 a 2016, todas as vendas de mais de 80 bp em 2 meses no swap de 10 anos). O QE2 pode ser lido como "último corte" e o taper como "primeira alta". Essas são as janelas mais perigosas para EM.
- **Beta muito negativo** dos juros EM contra os UST (em torno de −0,4, calculado com 3 meses de dados diários) sinalizou ótimas oportunidades para receber: Lehman em 2008 e 2018. Beta alto e positivo **não** é sinal de alerta.
- Para EMFX: uma queda de ~5% em 3 meses nos UST de 7 a 10 anos (cerca de +100 bp) costuma pesar sobre EMFX. Vendas menores dependem dos outros fatores. **Juros reais** americanos em alta prejudicam EMFX, enquanto **breakevens** em alta ajudam.

## Exemplos do livro
- **Taper tantrum (2013):** foi a exceção em que o crédito EM também sofreu com a alta dos UST. Em seis grandes vendas, o spread do EMBI abriu só duas vezes.
- **Fim de 2017/início de 2018:** o 10 anos americano subiu 60 bp e EMFX ficou muito forte. Uma venda pequena não basta para derrubar EMFX.

## Veja também
- [Aversão a risco quase não afeta juros EM](aversao-risco-juros-em.md)
- [Trade: aumentar duration](../../trades/duration-overweight.md)

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Overweight em duration (EM rates)](../../trades/duration-overweight.md), [Receiver (receber juros)](../../trades/receiver.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 2.4.
