---
type: Trading Rule
title: "Paciência: receba desde o último hike até perto do último corte"
description: "Receivers funcionam a partir do último hike (mesmo com carry negativo) até o último corte estar próximo; payers, de cerca de 3 meses antes do primeiro hike até perto do último hike."
tags: [ciclo, receiver, payer, paciencia, ultimo-hike, primeiro-hike]
x-wiki-asset-class: [em-rates]
x-wiki-trade-types: [receiver, payer]
x-wiki-book-section: "6.4-6.6, 6.16"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 6.4-6.6, 6.16"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Paciência: receba do último hike até perto do último corte

> **Regra:**
> - **Receba juros (ponta curta) a partir do último hike** e **mantenha até que reste só um corte**.
> - **Pague juros a partir de ~3 meses antes do primeiro hike** e **mantenha até perto do último hike**.
> - Não tente antecipar demais ("o mercado precifica 4 altas, mas eu acho que serão 3, então vou receber agora"). O mercado costuma precificar **cada vez mais** altas enquanto o aperto dura.

## Por que funciona
- **Os BCs andam devagar:** risco de reputação ("Yellen chega ao aeroporto três horas antes do voo"), **viés de confirmação** (quem acabou de subir juros porque vê uma economia forte demora a enxergar fraqueza) e, em EM, às vezes o **ministro da Fazenda está na mesa**.
- Ciclos longos: altas do Fed duram em média **14 meses** e cortes, **~19 meses** (desde 1987).
- A regra continua funcionando justamente porque **não dá para saber com certeza** qual hike é o último. Se desse para operar no piloto automático, ela pararia de funcionar.

## Evidência
- **EUA (1996 em diante):** receber o swap de 1 ano a partir do último hike, com carry, dá lucro até o último corte. Receber dá mais lucro que pagar: os cortes são maiores, houve um bull market de renda fixa e existe prêmio de risco.
- **EM:** há muito mais ciclos, então o resultado é mais robusto. Para payers, o **ponto ideal** vai de **~20 dias úteis antes até ~60 dias úteis depois do primeiro hike**. Payers perdem dinheiro até o último corte e andam de lado depois. Em EM, o prêmio de risco a favor de receivers é ainda maior (risco de alta de emergência).

## Exemplo do livro: o ciclo do Brasil em 2011
- **Junho de 2011:** o BCB sobe para 12,25% com comunicado hawkish. Os juros sobem.
- **Julho de 2011:** mais +25 bp, mas o comunicado **tira a frase sobre novas altas**. Foi o topo. O swap de 1 ano caiu abaixo da Selic **no dia do último hike** (sinal para receber). A inflação fez pico em setembro (7,12%).
- **31/08/2011:** primeiro corte, que surpreendeu e foi visto como político (Dilma tinha pedido juros menores). A ponta longa (5 anos) subiu **13 bp por um único dia** e depois acompanhou o rali. Os breakevens subiram por 2 dias e voltaram. Os juros caíram por **mais de um ano**.
- Lição: "é mais difícil do que parece um banco central perder credibilidade" e "raramente compensa brigar com o BC".

## Veja também
- [Inflação no pico](pico-da-inflacao.md)
- [Steepeners e flatteners](steepeners-e-flatteners.md)

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Receiver (receber juros)](../../trades/receiver.md), [Payer (pagar juros)](../../trades/payer.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seções 6.4–6.6 e 6.16.
