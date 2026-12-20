---
type: Concept
title: "Testes não paramétricos: sinal, postos e sequências"
description: "Testes que não supõem normalidade: do sinal e dos postos com sinal para a mediana, soma de postos para comparar duas amostras e o teste de sequências (runs) para aleatoriedade."
tags: [nao-parametrico, teste-do-sinal, wilcoxon, postos, runs-test, aleatoriedade]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Testes não paramétricos: sinal, postos e sequências

| Teste (Ross, cap. 12) | Pergunta | Estatística |
|---|---|---|
| **Sinal** | a mediana é m₀? | número de observações abaixo de m₀ ~ binomial(n, ½) sob H0 |
| **Postos com sinal** (Wilcoxon) | a distribuição é simétrica em torno de m₀? | soma dos postos de \|xᵢ−m₀\| das observações abaixo de m₀ |
| **Soma de postos** (Wilcoxon/Mann-Whitney) | duas amostras vêm da mesma distribuição? | soma dos postos da primeira amostra na amostra combinada |
| **Sequências (runs)** | a ordem é aleatória? | número de sequências de valores iguais |

## Teste de sequências
Com n uns e m zeros em ordem aleatória, a distribuição do número de sequências R é conhecida exatamente (eq. 12.5.1). Exemplo 12.5a: um time com 20 vitórias e 10 derrotas em 30 jogos, com 20 sequências (sempre ganhou depois de perder): p-valor 0,018, a aleatoriedade é rejeitada a 5%.[^ross] Dados contínuos viram binários comparando cada valor com a mediana.

## Em trading
- **Mediana do retorno:** o teste do sinal não é afetado por caudas grossas ([regra](../regras/inferencia/use-testes-robustos-com-caudas-grossas.md)).
- **Comparar duas estratégias** sem supor normalidade: soma de postos (amostras independentes) ou postos com sinal nas diferenças pareadas.
- **Sequências de ganhos e perdas:** poucas sequências indicam agrupamento (dependência, mudança de regime); muitas, alternância. Útil para checar se o P&L de um sistema é independente ([regra](../regras/monitoramento-e-simulacao/teste-sequencias-de-ganhos-e-perdas.md)).

**Trade-off:** quando os dados são normais, os testes não paramétricos perdem um pouco de poder; quando têm caudas grossas, ganham muito.

Implementação: `sign_test`, `signed_rank_statistic`, `runs_test` em [`estatistica.py`](../codigo/estatistica.py).

[^ross]: Ross (2009), cap. 12, exemplos 12.3a e 12.5a.
