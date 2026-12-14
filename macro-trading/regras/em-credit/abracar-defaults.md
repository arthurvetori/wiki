---
type: Trading Rule
title: "Abrace os defaults: compre a primeira emissão depois da reestruturação"
description: "Depois de um default, a alavancagem cai, a moeda fica barata e o prêmio exigido é alto; a primeira emissão pós-default quase sempre supera o índice. Antes do default, receba cupons na ponta curta e depois aposte na inversão."
tags: [default, reestruturacao, haircut, recuperacao, curva-de-credito]
x-wiki-asset-class: [em-credit]
x-wiki-trade-types: [credito-long, cds-curva]
x-wiki-book-section: "9.9"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 9.9"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Abrace os defaults

> **Regra:**
> - **Depois do default:** **compre os bonds quando o governo voltar ao mercado**. A **primeira emissão** saindo de um default quase sempre supera o índice. Não se preocupe muito com troca de governo ou com o tamanho do haircut.
> - **Antes do default:** se o default parece provável, mas não iminente, fique na **ponta muito curta** e **receba os cupons**. Quando ele ficar **iminente**, a curva de crédito **inverte com força** (as reestruturações pagam o mesmo preço em USD para todos os bonds). Quem está pessimista aposta nessa inversão.

## Por que funciona
- O default derruba a alavancagem. A recessão ajusta o balanço de pagamentos, a moeda fica barata (inflação → salário real menor → competitividade) e muitas vezes o governo cai. Mesmo assim, os investidores, ainda assustados, exigem um prêmio muito alto.
- O mercado tem **memória curta**: depois de 1998, quase toda reestruturação se resolveu em até 2 anos. O spread extra é de ~400 bp no 1º ano, ~250 bp no 2º e depois some (Borensztein e Panizza 2008). O ciclo global de crédito pesa mais que o histórico de default.
- **O governo muda em mais de 40% dos defaults** (50% numa amostra maior, o dobro do normal). Por isso os governos lutam até o fim e queimam reservas, o que leva a haircuts maiores.

## Ressalvas
- Defaults são correlacionados (recessão global, commodities em queda).
- **"Gradualmente, depois de repente" (Hemingway):** as reservas podem despencar muito rápido. Você provavelmente vai trocar de estratégia tarde e devolver parte dos cupons.
- Um preço abaixo de 50 centavos **não** é, por si só, sinal de venda ("50 cents says: so what?").

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Comprado em crédito EM](../../trades/credito-long.md), [Curva de CDS (steepener e flattener de crédito)](../../trades/cds-curva.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 9.9.
