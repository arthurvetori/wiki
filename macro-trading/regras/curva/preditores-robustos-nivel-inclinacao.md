---
type: Trading Rule
title: "Nível e inclinação são os preditores robustos do prêmio"
description: "Para estimar o retorno extra esperado da duration, fique com sinais simples: inclinação da curva e nível do yield em relação à inflação de tendência. Modelos de muitos fatores costumam ser ilusão estatística."
tags: [term-premium, previsibilidade, inclinacao, juro-real, robustez, duration]
x-wiki-asset-class: [em-rates]
x-wiki-trade-types: [duration-overweight, receiver, flattener]
sources:
  - id: bauerhamilton2018
    resource: ../../fontes/bauer-hamilton-2018-robust-premia.md
    title: "Bauer & Hamilton (2018)"
  - id: cieslak2015
    resource: ../../fontes/cieslak-povala-2015-expected-returns.md
    title: "Cieslak & Povala (2015)"
  - id: ludvigson2009
    resource: ../../fontes/ludvigson-ng-2009-macro-factors.md
    title: "Ludvigson & Ng (2009)"
  - id: cochrane2005
    resource: ../../fontes/cochrane-piazzesi-2005-bond-risk-premia.md
    title: "Cochrane & Piazzesi (2005)"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Nível e inclinação são os preditores robustos do prêmio

> **Regra:** para decidir **quanto** de duration carregar, use dois sinais simples:
> 1. **Inclinação** da curva (2s10s ou 3m10y): mais inclinada, maior o prêmio esperado.
> 2. **Nível contra a inflação de tendência** (juro real *ex ante*, ou yield menos a média móvel longa da inflação): mais alto, maior o prêmio esperado.
>
> Desconfie de modelos com dezenas de fatores macro ou de combinações complexas de forwards que prometem R² alto.

## Por que funciona
- Com inferência robusta à persistência dos regressores, **só nível e inclinação** sobrevivem como preditores do excesso de retorno.[^bauerhamilton2018]
- Medir o nível **contra a inflação de tendência** (o "ciclo" de juros) concentra a informação sobre o prêmio e supera o fator de forwards de Cochrane e Piazzesi.[^cieslak2015]
- É o mesmo princípio do valuation por [juro real](../../conceitos/juro-real.md) no livro de Willer, que funciona em EM.

## Evidência
- Bauer e Hamilton (2018): os testes de Ludvigson e Ng têm tamanho real de até 54% (contra 5% nominais). O ganho de R² dos fatores macro (0,25 → 0,35) fica dentro do intervalo do bootstrap.[^bauerhamilton2018]
- Cieslak e Povala (2015): R² de até ~60% dentro da amostra e ≈30% fora, para retornos de 1 ano dos Treasuries.[^cieslak2015]

## Ressalvas
- Mesmo os sinais robustos explicam uma parte **modesta** do retorno. Sirvem para inclinar o portfólio, não para apostas concentradas.
- Retornos anuais sobrepostos fazem o sinal "andar devagar". Os erros também se acumulam devagar, e uma fase ruim pode durar anos.
- Ludvigson e Ng (2009) continua sendo uma referência importante. A ideia de que o prêmio é **contracíclico** não foi refutada, só a força estatística dos fatores macro.[^ludvigson2009]
- Em EM, a "inflação de tendência" é mais difícil de medir (metas que mudam, choques cambiais). O livro de Willer sugere o **centro da meta** ou a média de 5 anos.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Overweight em duration (EM rates)](../../trades/duration-overweight.md), [Receiver (receber juros)](../../trades/receiver.md), [Flattener (aposta no achatamento da curva)](../../trades/flattener.md)
<!-- /trades:auto -->

[^bauerhamilton2018]: Bauer & Hamilton (2018), *Review of Financial Studies*; NBER w23480.
[^cieslak2015]: Cieslak & Povala (2015), *Review of Financial Studies* 28(10).
[^ludvigson2009]: Ludvigson & Ng (2009), *Review of Financial Studies* 22(12).
