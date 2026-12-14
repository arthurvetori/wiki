---
type: Trade Type
title: "FX direcional (EM contra USD)"
description: "Comprar ou vender uma moeda EM ou o índice EMFX contra o USD, à vista, por NDF ou por forward."
tags: [fx, usd, ndf, spot]
x-wiki-asset-class: [emfx]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# FX direcional (EM contra USD)

**O que é:** posição **comprada ou vendida em moeda EM contra o USD**, à vista, por forward ou por **NDF** (non-deliverable forward, liquidado em USD, usado em moedas não conversíveis como KRW, TWD, INR, BRL offshore e ARS).

## Lembretes do livro
- ~66% do movimento de EMFX vem da macro global (DXY, S&P, US HY, commodities). A direção deve vir da visão macro.
- Juros locais subindo **não** valorizam uma moeda EM.
- Opere contra o USD (e não contra o índice EMFX) quando um país grande dita o tom (intervenção, alta de emergência).

## Regras que usam este trade

<!-- regras:auto -->
* [A sequência de defesa da moeda em EM](../regras/emfx-eventos/sequencia-de-defesa-da-moeda.md) - Diante de uma depreciação forte, os governos EM seguem uma ordem: intervenção, alta de emergência de juros, controle de capital ou FMI.
* [Alta de juros de emergência funciona se a moeda já estiver barata](../regras/emfx-eventos/alta-emergencial-de-juros.md) - Altas de emergência valorizam o FX por cerca de 10 dias e depois o estabilizam; só funcionam se a moeda já desvalorizou muito (mais de 30 desvios-padrão diários em 100 dias) e está barata pelo REER.
* [Big data e machine learning em EM: foque no CPI e na China](../regras/portfolio/big-data-e-ml.md) - Big data é uma corrida armamentista em que só quem chega primeiro ganha. Em renda fixa EM, use para prever o CPI oficial (web scraping) e a atividade real chinesa (satélites); use ML supervisionado com interpretação humana.
* [Controle de capital e FMI](../regras/emfx-eventos/controle-de-capital-e-fmi.md) - Controles leves quase não funcionam; com controles severos, pare de operar a direção e opere o spread onshore/offshore; o FMI estabiliza o FX só cerca de 25 dias a 3 meses depois.
* [Crescimento: compre EMFX quando o índice de surpresas EM cruza zero para cima](../regras/emfx/crescimento-surpresas-economicas.md) - O fator crescimento foi o mais rentável em EMFX: compre quando o índice de surpresas econômicas EM cruza zero de baixo para cima e venda quando cruza de volta.
* [Dados econômicos: siga CPI e FOMC, ignore o payroll](../regras/emfx-eventos/dados-economicos-cpi-fomc.md) - Surpresas hawkish de CPI, FOMC e ISM (swap de 2 anos dos EUA andando mais de 1 desvio-padrão) enfraquecem EMFX ~0,7-0,8% em 20 dias; o NFP não tem continuidade; dados chineses são menos confiáveis.
* [Eleições EM: venda a moeda de 3 meses a 2 semanas antes e compre 2 semanas antes](../regras/emfx-eventos/eleicoes-em-padrao.md) - Em eleições com um candidato contra o mercado, a moeda cai de 6 a 3 meses antes, vira cerca de 2 semanas antes e sobe depois; o padrão foi muito consistente na Latam.
* [Estímulo chinês move as moedas de commodities](../regras/china/estimulo-china-moedas-commodities.md) - O impulso de crédito e as condições monetárias da China antecedem ou acompanham as moedas EM de commodities; atrasos do FX são oportunidades.
* [Fluxos vêm depois do preço; use-os para medir posicionamento](../regras/emfx/fluxos-seguem-o-preco.md) - Fluxos de equity e FX acompanham o preço ou vêm depois; surtos de fluxo alavancado sem força correspondente do FX e posicionamento extremo antes de choques são úteis.
* [Intervenção cambial: faça raramente ou faça grande](../regras/emfx-eventos/intervencao-cambial.md) - Intervenções grandes ou raras funcionam por cerca de 10 a 20 dias; opere a favor do BC, contra o índice EMFX ou contra o USD se o país dita o tom.
* [Juros EM não ajudam o FX: identifique as moedas EM de verdade](../regras/emfx/juros-em-nao-ajudam-fx.md) - Em EMFX, diferencial de juros subindo não valoriza a moeda (ao contrário do G10); moedas com IR negativo nesse teste são as EM de verdade.
* [Posicionamento é indicador de tendência, não contrário](../regras/emfx/posicionamento-tendencia.md) - O posicionamento da CFTC em MXN mostrou que seguir o consenso dá excesso de retorno; fundos EM perdendo num mercado em queda trazem mais queda.
* [Siga o PBOC pelo fixing do CNY](../regras/china/siga-o-pboc-fixing-cny.md) - Desvios do fixing do CNY em relação ao modelo do mercado (cerca de 10 bp em média móvel de 5 dias) costumam inverter a direção da moeda; em geral, opere a favor do PBOC.
<!-- /regras:auto -->
