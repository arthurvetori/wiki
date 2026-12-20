---
type: Trade Type
title: "Aplicação: testar se há padrão (ou se é ruído)"
description: "Antes de operar um padrão, testar se os dados são compatíveis com aleatoriedade: sequências (runs), autocorrelação, razão de variâncias e tabelas de contingência."
tags: [aleatoriedade, runs-test, autocorrelacao, razao-de-variancias, aplicacao]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
  - id: ext
    resource: ../fontes/referencias-estatistica-financeira.md
    title: "Referências de estatística financeira"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Aplicação: testar se há padrão (ou se é ruído)

**Ferramentas:**
| Pergunta | Teste |
|---|---|
| ganhos e perdas se alternam ou se agrupam além do acaso? | sequências (runs), Ross 12.5 |
| retornos de hoje preveem os de amanhã? | autocorrelação com erro-padrão ~1/√n; Ljung-Box para várias defasagens |
| o preço segue passeio aleatório? | razão de variâncias de Lo e MacKinlay (1988): `Var(r_k)/(k·Var(r_1))` ≈ 1 sob passeio aleatório[^lm1988] |
| o sinal está associado ao resultado? | tabela de contingência 2×2 (Ross 11.4) ou teste de permutação (15.4) |

**Exemplo do livro:** 20 vitórias e 10 derrotas com 20 sequências dá p-valor 0,018: o time sempre voltou a ganhar depois de perder, padrão improvável por acaso.[^ross]

**Cuidados:**
- **Volatilidade:** o agrupamento de volatilidade torna os testes de autocorrelação ingênuos otimistas demais; use versões robustas a heterocedasticidade.
- **Mineração:** testar muitos padrões e relatar o significativo é o problema dos [múltiplos testes](../regras/inferencia/p-valor-nao-e-probabilidade-da-hipotese.md).
- **Significativo não é lucrativo:** uma autocorrelação de 0,02 pode ser significativa com muitos dados e não pagar os custos.

Implementação: `runs_test`, `chi2_goodness_of_fit`, `permutation_test_mean_diff` em [`estatistica.py`](../codigo/estatistica.py).

[^ross]: Ross (2009), seções 11.4, 12.5 e 15.4.
[^lm1988]: Lo e MacKinlay (1988), *Review of Financial Studies* 1(1).

## Regras que usam este trade

<!-- regras:auto -->
* [Corrija o erro-padrão para autocorrelação e volatilidade variável](../regras/inferencia/corrija-o-erro-padrao-para-dependencia.md) - As fórmulas de livro supõem observações independentes. Retornos de estratégias, sobretudo com posições que se sobrepõem, têm autocorrelação e volatilidade em grupos. Use Newey-West ou bootstrap em blocos.
* [Não regrida preços em preços: use retornos ou teste cointegração](../regras/modelagem/nao-regrida-precos-em-precos.md) - Duas séries com tendência têm correlação e R² altos mesmo sem relação nenhuma (regressão espúria). Regrida retornos em retornos; regredir níveis só faz sentido com cointegração testada.
* [O p-valor não é a probabilidade de a estratégia ser falsa](../regras/inferencia/p-valor-nao-e-probabilidade-da-hipotese.md) - O p-valor é a chance de um resultado tão bom se a estratégia não tivesse valor. A probabilidade de a estratégia ter valor depende também de quão raras são as boas ideias e de quantas foram testadas.
* [Teste as sequências de ganhos e perdas](../regras/monitoramento-e-simulacao/teste-sequencias-de-ganhos-e-perdas.md) - Se as perdas vêm agrupadas além do acaso, os trades não são independentes: o risco de drawdown é maior que o calculado e pode haver mudança de regime. O teste de sequências mede isso sem supor distribuição.
* [Teste o sinal por permutação](../regras/monitoramento-e-simulacao/teste-o-sinal-por-permutacao.md) - Embaralhe o sinal no tempo (ou entre ativos) muitas vezes e refaça o backtest. Se o resultado real não se destaca da distribuição embaralhada, o sinal não tem informação, por melhor que pareça.
<!-- /regras:auto -->
