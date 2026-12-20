---
type: Concept
title: "Decaimento de alfa e crowding"
description: "Por que estratégias quantitativas perdem força: publicação, capital entrando no mesmo sinal, custos crescentes. E o risco de cauda de estratégias lotadas, que vendem juntas na mesma hora."
tags: [decaimento, crowding, capacidade, liquidez, agosto-2007]
x-wiki-asset-class: [quant-acoes, quant-multiativos]
sources:
  - id: metodo
    resource: ../fontes/metodologia-de-backtest-e-execucao.md
    title: "Referências de metodologia de backtest"
  - id: arbest
    resource: ../fontes/arbitragem-estatistica-e-microestrutura.md
    title: "Referências de arbitragem estatística e microestrutura"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Decaimento de alfa e crowding

## Decaimento
- **Publicação:** McLean e Pontiff (2016) estimam que os retornos de 97 preditores caem 26% fora da amostra original (limite superior do efeito de data mining) e 58% depois da publicação; a diferença, ~32%, atribuem a investidores que passam a operar o sinal.[^mp2016]
- **Quedas maiores** onde o retorno dentro da amostra era maior e onde o arbitrador tem menos custo (ações líquidas).
- **Correlação:** depois da publicação, a carteira do preditor passa a se correlacionar mais com outras anomalias publicadas, sinal de que o mesmo capital opera todas.

## Crowding
Quando muitos gestores têm a mesma carteira, a estratégia passa a depender do comportamento deles:
- **Agosto de 2007:** a liquidação de grandes carteiras quant market-neutral derrubou estratégias parecidas em poucos dias, sem notícia fundamental; quem estava alavancado teve de vender também.[^kl2011]
- **Momentum:** crashes concentrados em viradas de mercado ([regra](../regras/fatores/momentum-quebra-na-virada-do-mercado.md)).

## Como medir e reagir
- Correlação dos retornos da estratégia com índices de fatores e de hedge funds.
- Spread de avaliação entre as pernas compradas e vendidas (valuation spread) e taxa de aluguel das ações vendidas.
- Limites de alavancagem e de liquidez **antes** da crise, não durante.

[^mp2016]: McLean e Pontiff (2016), *Journal of Finance* 71(1).
[^kl2011]: Khandani e Lo (2011), *Journal of Financial Markets* 14(1).
