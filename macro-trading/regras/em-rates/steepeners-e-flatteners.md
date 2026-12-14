---
type: Trading Rule
title: "Steepeners são receivers para medrosos; flatteners são payers para medrosos"
description: "O 2s10s abre (steepening) a partir de alguns meses antes do primeiro corte e fecha (flattening) indo para o primeiro hike; o 1s2s faz o contrário. Investidores limitados por caixa devem usar a ponta longa."
tags: [curva, steepener, flattener, 2s10s, 1s2s, bull-steepening]
x-wiki-asset-class: [em-rates]
x-wiki-trade-types: [steepener, flattener]
x-wiki-book-section: "6.7-6.8, 6.17"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 6.7-6.8, 6.17"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Steepeners e flatteners: as versões "medrosas" de receivers e payers

> **Regra:**
> - **Ciclo de corte:** [steepener](../../trades/steepener.md) 2s10s (neutro em DV01), começando alguns meses **antes do primeiro corte**. É parecido com um receiver, mas com **Sharpe maior** e **carry menos negativo**. Em EM, a aversão a risco também abre a curva, então o steepener protege.
> - **Ciclo de alta:** [flattener](../../trades/flattener.md) 2s10s indo para o **primeiro hike**. Funciona pior que o steepener, como acontece com payers e receivers.
> - **Exceção, o 1s2s:** **fecha** depois do último hike (o tempo médio entre o último hike e o primeiro corte do Fed é de ~10 meses, então sobra pouco DV01 no swap de 1 ano) e **abre** depois do último corte. Atenção: o swap de 1 ano "rola" rápido pela curva e o trade precisa ser rebalanceado o tempo todo.
> - **Investidor limitado por caixa:** mesmo com a curva abrindo, ponha a duration na **ponta longa ou no miolo**. Pelo mesmo caixa, o 10 anos rende mais que o 1 ano no ciclo de corte.

## Frequência dos movimentos de curva (EUA 1990–2009, mensal)
| Movimento | Frequência |
|---|---|
| Bull steepening | 27% |
| Bear flattening | 22% |
| Bull flattening | 21% |
| Bear steepening | 15% |
| Misto | 15% |

Bull steepening é 29% mais provável que bear steepening, e bear flattening, 40% mais provável que bull flattening. Bull flattening aparece em picos de aversão a risco com inflação alta. Bear steepening aparece quando o BC perde credibilidade.

## Em EM
- Os mesmos padrões valem (2s5s no Brasil).
- **Melhores flatteners:** ciclo local de alta **e** UST se valorizando. **Melhores steepeners:** ciclo local de corte **e** UST se desvalorizando.
- Uma alta de emergência inverte a lógica: a curva **fecha** com força (é raro).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Steepener (aposta na inclinação da curva)](../../trades/steepener.md), [Flattener (aposta no achatamento da curva)](../../trades/flattener.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seções 6.7–6.8 e 6.17.
