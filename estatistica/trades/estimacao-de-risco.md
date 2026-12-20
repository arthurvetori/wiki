---
type: Trade Type
title: "Aplicação: estimar VaR e risco de cauda"
description: "Escolher a distribuição para medir risco: normal (paramétrico), empírica (histórico), t de Student ou simulação. A escolha muda muito o número nas caudas."
tags: [var, expected-shortfall, distribuicoes, caudas, aplicacao]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Aplicação: estimar VaR e risco de cauda

**Métodos:**
| Método | Como | Vantagem | Problema |
|---|---|---|---|
| Paramétrico normal | `VaR = z_α·σ·valor` | simples, suave | subestima caudas ([fatos estilizados](../conceitos/fatos-estilizados-dos-retornos.md)) |
| t de Student | quantil de t com poucos graus, reescalado | caudas mais grossas | escolher os graus de liberdade |
| Histórico | percentil dos retornos passados | sem supor distribuição | depende da janela; poucos pontos na cauda |
| Monte Carlo | simular o modelo de risco | capta não linearidades (opções) | depende do modelo ([simulação](simulacao-de-monte-carlo.md)) |
| Limite de Chebyshev | `P(\|X−μ\| ≥ kσ) ≤ 1/k²` | vale para qualquer distribuição | muito conservador |

**Precisão:** o VaR de 99% com 250 dias se apoia em 2 ou 3 observações; o erro de estimação é grande. Um intervalo por bootstrap mostra isso ([Ross, cap. 15](../conceitos/simulacao-bootstrap-e-permutacao.md)).[^ross]

**Validação (backtesting de VaR):** as exceções devem ocorrer na frequência certa (teste binomial ou de Kupiec) e de forma independente no tempo (teste de sequências ou de Christoffersen). Veja [testes de aderência](../conceitos/testes-de-aderencia-e-independencia.md) e a [regra do ES](../../derivativos/regras/risco-de-mercado/use-expected-shortfall-alem-do-var.md).

[^ross]: Ross (2009), seções 2.4, 5.5 e cap. 15.

## Regras que usam este trade

<!-- regras:auto -->
* [A diversificação é limitada pela correlação média](../regras/modelagem/diversificacao-e-limitada-pela-correlacao.md) - Com n posições de mesma volatilidade e correlação ρ, o risco da carteira tende a σ√ρ quando n cresce. Acrescentar posições correlacionadas quase não reduz risco; procure fontes independentes.
* [Encolha estimativas ruidosas na direção de uma referência](../regras/modelagem/encolha-estimativas-ruidosas.md) - Retornos esperados, betas e covariâncias estimados são ruidosos; otimizadores amplificam o ruído. Combine a estimativa com uma referência (zero, a média, o equilíbrio), com peso pela precisão.
* [Não suponha normalidade nas caudas](../regras/modelagem/nao-suponha-normalidade-nas-caudas.md) - A normal funciona no meio da distribuição e falha nas caudas: quedas de 5 desvios que a normal diz quase impossíveis acontecem algumas vezes por década. Meça risco de cauda com t de Student, dados históricos ou Chebyshev.
<!-- /regras:auto -->
