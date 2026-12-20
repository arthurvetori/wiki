---
type: Concept
title: "Validação: walk-forward e validação cruzada com purga"
description: "Como separar treino e teste em séries temporais financeiras: janelas walk-forward, k-fold com purga e embargo para rótulos que se sobrepõem, e o papel do período fora da amostra intocado."
tags: [validacao, walk-forward, cross-validation, purga, embargo, machine-learning]
x-wiki-asset-class: [quant-acoes, quant-multiativos]
sources:
  - id: metodo
    resource: ../fontes/metodologia-de-backtest-e-execucao.md
    title: "Referências de metodologia de backtest"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Validação: walk-forward e validação cruzada com purga

## Por que o k-fold comum falha
Em finanças, observações vizinhas se sobrepõem: o rótulo "retorno dos próximos 20 dias" na data t compartilha 19 dias com o de t+1. Se t está no treino e t+1 no teste, a informação vaza e o teste fica otimista.

## Opções
| Método | Como funciona | Vantagem | Limite |
|---|---|---|---|
| **Hold-out** | separa um período final que só é usado uma vez | simples e honesto | um único caminho histórico; muito sensível ao regime do período final |
| **Walk-forward** | estima na janela [t−W, t], testa em [t, t+h], avança | imita o uso real | usa pouco dado no começo; ainda é um caminho só |
| **K-fold com purga e embargo** | retira do treino as observações cujos rótulos se sobrepõem ao teste (purga) e uma faixa logo depois do teste (embargo) | usa todos os dados e gera vários caminhos | exige saber o horizonte de cada rótulo |
| **CV combinatória (CPCV)** | combina blocos de teste para gerar muitos caminhos de backtest | distribuição de Sharpes, não um número só | mais custosa |

As três últimas vêm de López de Prado (2018), cap. 7 e 12.[^ldp2018]

## Regra prática
Guarde um período **fora da amostra** que não será tocado até a decisão final. Cada vez que você olha para ele e ajusta algo, ele deixa de ser fora da amostra.

[^ldp2018]: López de Prado (2018), *Advances in Financial Machine Learning*, cap. 7 e 12.
