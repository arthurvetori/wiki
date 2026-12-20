---
type: Trading Rule
title: "Espere metade do retorno publicado"
description: "Retornos de anomalias publicadas caem cerca de um quarto fora da amostra original e mais da metade depois da publicação. Planeje com o número descontado."
tags: [decaimento, publicacao, anomalias, capacidade]
x-wiki-asset-class: [quant-acoes]
x-wiki-trade-types: [momentum-cross-section, trend-following, valor, carry-multiativos, baixo-risco, qualidade, multifator, pares, stat-arb-residual, reversao-curto-prazo, pead]
sources:
  - id: metodo
    resource: ../../fontes/metodologia-de-backtest-e-execucao.md
    title: "Referências de metodologia de backtest"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Espere metade do retorno publicado

> **Regra:**
> 1. Para um sinal tirado da literatura, use como expectativa **cerca de metade** do retorno do artigo.
> 2. Desconte mais se o retorno dentro da amostra era muito alto ou se o sinal é fácil de operar (ações grandes e líquidas).
> 3. Acompanhe a correlação do sinal com outras anomalias conhecidas: se sobe, o capital chegou.

## Evidência
McLean e Pontiff (2016), em 97 preditores: retornos 26% menores fora da amostra e 58% menores depois da publicação. Eles interpretam os 26% como limite superior do efeito de data mining e a diferença (~32%) como efeito de investidores que passam a operar o sinal. A queda é maior onde o retorno original era maior e onde os custos de arbitragem são menores.[^mp2016]

## Ressalvas
- Prêmios de risco genuínos (que pagam por suportar algo ruim) devem decair menos que erros de apreçamento.
- O efeito é médio; alguns sinais quase não decaem, outros somem.

Veja [decaimento de alfa e crowding](../../conceitos/decaimento-de-alfa-e-crowding.md).

[^mp2016]: McLean e Pontiff (2016), *Journal of Finance* 71(1).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Momentum cross-section (vencedores menos perdedores)](../../trades/momentum-cross-section.md), [Trend following (time-series momentum)](../../trades/trend-following.md), [Valor (barato menos caro)](../../trades/valor.md), [Carry multiativos](../../trades/carry-multiativos.md), [Baixo risco (betting against beta)](../../trades/baixo-risco.md), [Qualidade (quality minus junk)](../../trades/qualidade.md), [Carteira multifator (valor + momentum + carry + qualidade)](../../trades/multifator.md), [Pairs trading](../../trades/pares.md), [Arbitragem estatística por resíduos (PCA ou ETFs)](../../trades/stat-arb-residual.md), [Reversão de curto prazo](../../trades/reversao-curto-prazo.md), [Drift pós-resultado (PEAD)](../../trades/pead.md)
<!-- /trades:auto -->
