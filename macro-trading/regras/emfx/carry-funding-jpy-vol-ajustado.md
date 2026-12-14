---
type: Trading Rule
title: "Carry trade: financie em JPY e ajuste por volatilidade"
description: "O carry simples financiado em USD não gerou lucro desde 2011; financiar em JPY/EUR, ajustar por volatilidade e cortar com vol implícita global em alta melhora o resultado."
tags: [carry, jpy, volatilidade, funding, overlay]
x-wiki-asset-class: [emfx]
x-wiki-trade-types: [carry-trade]
x-wiki-book-section: "4.2-4.3"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 4.2-4.3"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Carry trade: financie em JPY e ajuste por volatilidade

> **Regra:** o [carry trade](../../trades/carry-trade.md) **na forma mais simples** (comprar as moedas de maior juro contra o USD) **deixou de funcionar** desde 2011, por causa do bull market do USD. Para melhorar:
> 1. **Diversifique o funding**: **JPY** (melhor retorno acumulado) ou EUR (Sharpe maior que USD).
> 2. **Ranqueie por carry/volatilidade** e **pondere as posições pela volatilidade**.
> 3. **Corte posições quando a volatilidade implícita dos ativos macro globais subir**. A vol implícita é melhor que a realizada para sinalizar perigo.

## Evidência
- O carry de 4 moedas financiado em USD fez o pico em 2011, voltou ao pico no fim de 2017 e caiu de novo em 2018.
- Long-short (4 maiores contra 4 menores carry) baixa a volatilidade, mas também o retorno. O IR é **menor** que o do long-only. Com ajuste por volatilidade, o long-short faz novas máximas até 2016.
- O overlay de risco com vol implícita melhora bastante o retorno, mesmo comparado ao carry long-only ajustado por vol.
- Juros menores, sozinhos, não explicam a piora. Para o carry voltar com força, seria preciso juros EM de volta aos níveis de 2004 ou uma virada do DXY.

## Veja também
- [Hedges baratos](hedges-baratos-emfx.md)
- [Ajuste por volatilidade](../../conceitos/ajuste-por-volatilidade.md)
- [Carry](../../conceitos/carry.md)

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Carry trade em FX](../../trades/carry-trade.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seções 4.2–4.3 e 4.13.
