---
type: Trading Rule
title: "Teste o sinal por permutação"
description: "Embaralhe o sinal no tempo (ou entre ativos) muitas vezes e refaça o backtest. Se o resultado real não se destaca da distribuição embaralhada, o sinal não tem informação, por melhor que pareça."
tags: [permutacao, sinal, backtest, hipotese-nula]
x-wiki-asset-class: [estatistica]
x-wiki-trade-types: [teste-de-estrategia, teste-de-aleatoriedade, classificacao-de-sinais]
sources:
  - id: ross2009
    resource: ../../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Teste o sinal por permutação

> **Regra:**
> 1. Gere a distribuição do resultado sob H0 ("o sinal não tem relação com o retorno futuro") **permutando o sinal** e refazendo o backtest com os mesmos custos e regras.
> 2. O p-valor é a fração das permutações com resultado tão bom quanto o real.
> 3. Para sinais com persistência, permute em **blocos** ou desloque o sinal circularmente no tempo, para preservar a autocorrelação do próprio sinal.

## Por que funciona
Ross apresenta os testes de permutação (15.4): sob H0, todas as atribuições são igualmente prováveis, e o p-valor exato não depende de normalidade.[^ross] No backtest, isso controla tudo o que a estratégia faz além do sinal: exposição média ao mercado, giro, custos.

## Exemplo
Uma estratégia comprada 70% do tempo num mercado que subiu tem retorno positivo mesmo com um sinal aleatório. A permutação preserva a fração de 70% e mostra quanto do resultado vem do sinal e quanto da exposição média.

## Ressalvas
A permutação testa "nenhuma informação", não "lucro depois de custos" nem "robustez fora da amostra". Com muitas variantes testadas, aplique a permutação ao **melhor** resultado de cada rodada (como no teste de White).

[^ross]: Ross (2009), seção 15.4.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Aplicação: testar se uma estratégia ganha dinheiro](../../trades/teste-de-estrategia.md), [Aplicação: testar se há padrão (ou se é ruído)](../../trades/teste-de-aleatoriedade.md), [Aplicação: classificar sinais com regressão logística](../../trades/classificacao-de-sinais.md)
<!-- /trades:auto -->
