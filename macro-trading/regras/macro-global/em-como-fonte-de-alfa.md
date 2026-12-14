---
type: Trading Rule
title: "EM como fonte de alfa: onde concentrar a seleção de países"
description: "Retornos de EM não se replicam com ativos do G10; a dispersão entre países é maior em FX e crédito do que em juros."
tags: [alfa, dispersao, selecao-de-paises, hedge]
x-wiki-asset-class: [emfx, em-rates, em-credit]
x-wiki-trade-types: [fx-valor-relativo, alocacao]
x-wiki-book-section: "1.2-1.4"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 1.2-1.4"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# EM como fonte de alfa: onde concentrar a seleção de países

> **Regra:** para investidores sem alavancagem, faça a seleção de países sobretudo em **FX e crédito**, não em juros locais. Para juros locais, prefira posições **com hedge de FX** e alavancadas, em vez de carregar o risco cambial sem hedge.

## Por que funciona
- Quase toda a volatilidade do índice de juros locais (GBI-EM) vem do câmbio. Com hedge cambial, os juros locais oscilam menos até que os índices de crédito.
- A dispersão de retornos entre países (o decil superior menos o inferior) teve mediana de **6,9% em EMFX**, **6,3% no EMBI** e só **4,0% em juros locais** (2004–2018). Juros locais têm um componente forte de Treasuries, por isso se movem mais juntos.
- O GBI-EM supera com folga uma réplica feita com Treasuries e DXY (betas móveis de 1 ano). Logo, EM traz alfa próprio. Ainda assim, a correlação é alta o bastante para que ativos do G10 sirvam de **hedge** para uma carteira EM.

## Como operar
- Quem não tem como prever o câmbio deve preferir juros locais **com hedge de FX** e alavancados ao risco EM sem hedge.
- Em EMFX, o IR é baixo demais para comprar e segurar. É preciso operar de forma ativa (veja [regras de EMFX](../emfx/index.md)).

## Exemplos do livro
- No período estudado, a América Latina deu os maiores retornos em dívida local e externa, coerente com seu carry alto. A Ásia teve o menor retorno, mas também a menor volatilidade, e um IR competitivo em juros locais.
- O alfa dos fundos de crédito EM vem em boa parte de ficar **overweight em high yield**: beta médio de 10% e cerca de 37% do excesso de retorno. A primeira componente principal explica ~90% da variância dos fundos. Isso mostra que eles se comportam como manada.

## Ressalvas
- Ficar overweight em high yield é uma estratégia de mercado em alta. Num mercado em baixa, a principal fonte histórica de alfa dos fundos deixa de funcionar.
- Custos e impostos locais (retenção na fonte na Indonésia, Colômbia e Brasil; o IOF do Brasil) pesam mais em dívida local que em crédito.

## Veja também
- [65% global, 35% local](65-global-35-local.md)
- [Information ratio](../../conceitos/information-ratio.md)

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [FX valor relativo (cross EM/EM)](../../trades/fx-valor-relativo.md), [Construção de carteira e alocação](../../trades/alocacao.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), cap. 1.
