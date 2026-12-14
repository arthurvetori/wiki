---
type: Trade Type
title: "FX valor relativo (cross EM/EM)"
description: "Comprar uma moeda EM contra outra de volatilidade parecida (ou contra uma cesta) para isolar a história local do fator dólar."
tags: [fx, cross, valor-relativo, funding]
x-wiki-asset-class: [emfx]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# FX valor relativo (cross EM/EM)

**O que é:** comprar uma moeda EM e **financiar com outra moeda EM** (ou uma cesta) de **volatilidade parecida**, ajustando o tamanho pela vol. Assim se tira a direção do USD.

## Exemplos do livro
- **INR contra IDR** em 2013, quando a balança comercial indiana melhorou.
- **CEEMEA contra Ásia** com EUR forte. **Latam contra Ásia** com commodities fortes.
- Histórias locais (eleições, escândalos) devem ser operadas assim, não contra o USD.
- Cestas de ranking **4 melhores contra 4 piores** (carry, valuation, momentum), ajustadas por vol.

## Regras que usam este trade

<!-- regras:auto -->
* [65% global, 35% local: direção vem da macro global](../regras/macro-global/65-global-35-local.md) - A macro global explica cerca de 2/3 dos retornos de EMFX, crédito e ações EM; juros locais são a exceção (36%).
* [Conta corrente: olhe a melhora, não o nível](../regras/emfx/conta-corrente-melhora-nao-nivel.md) - Comprar superavitários e vender deficitários perde dinheiro (é o oposto do carry); combinar o rank de carry com a melhora de 6 meses na balança comercial funciona.
* [EM como fonte de alfa: onde concentrar a seleção de países](../regras/macro-global/em-como-fonte-de-alfa.md) - Retornos de EM não se replicam com ativos do G10; a dispersão entre países é maior em FX e crédito do que em juros.
* [Intervenção cambial: faça raramente ou faça grande](../regras/emfx-eventos/intervencao-cambial.md) - Intervenções grandes ou raras funcionam por cerca de 10 a 20 dias; opere a favor do BC, contra o índice EMFX ou contra o USD se o país dita o tom.
* [Otimista com EUR: overweight CEEMEA contra Ásia](../regras/macro-global/eur-forte-ceemea-vs-asia.md) - Nenhuma moeda EM tem beta negativo ao EUR; CEEMEA tem os maiores betas e a Ásia os menores.
* [Otimista com commodities: overweight Latam contra Ásia](../regras/macro-global/commodities-latam-vs-asia.md) - A Latam produz e a Ásia consome commodities; petróleo mais caro valoriza quase todas as moedas EM, inclusive as de importadores.
* [Só o JPY é especial: separe produtores de consumidores de commodities](../regras/emfx/so-o-jpy-e-especial.md) - Fora JPY, CHF e em parte EUR, moedas G10 e EM reagem parecido à macro global; a divisão útil é produtor versus consumidor de commodities.
* [Valuation em FX: PPP é melhor que REER, e janela longa é melhor](../regras/emfx/valuation-ppp-reer-tot.md) - Valuation sozinho não é operável em FX; PPP supera REER, janelas de 10 anos são melhores e ajustar o REER pelos termos de troca leva o IR a 0,4.
<!-- /regras:auto -->
