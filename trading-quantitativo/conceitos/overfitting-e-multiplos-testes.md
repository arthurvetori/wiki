---
type: Concept
title: "Overfitting e múltiplos testes: t > 3, Sharpe deflacionado e PBO"
description: "Quando muitas estratégias são testadas, a melhor parece boa por acaso. Três ferramentas para corrigir: corte de t mais alto, Sharpe deflacionado e probabilidade de overfitting do backtest."
tags: [overfitting, multiplos-testes, deflated-sharpe, pbo, data-snooping]
x-wiki-asset-class: [quant-acoes, quant-multiativos]
sources:
  - id: metodo
    resource: ../fontes/metodologia-de-backtest-e-execucao.md
    title: "Referências de metodologia de backtest"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Overfitting e múltiplos testes: t > 3, Sharpe deflacionado e PBO

## O problema
Teste 100 estratégias sem habilidade nenhuma: em média, 5 terão p < 5%. O pesquisador vê só a vencedora. Em finanças isso acontece em escala: centenas de fatores publicados e milhões de backtests não publicados.

## Três correções
1. **Corte de t mais alto.** Harvey, Liu e Zhu (2016) ajustam a significância para o número de fatores já testados pela literatura e concluem que um fator novo deveria ter **t acima de cerca de 3,0**, não 2.[^hlz2016]
2. **Sharpe deflacionado (DSR).** Bailey e López de Prado (2014) calculam o Sharpe máximo esperado entre N tentativas sem habilidade e testam o Sharpe observado contra ele, corrigindo também por assimetria e curtose:[^bl2014]
   - `SR₀ = √V[SR] · ((1−γ)·Φ⁻¹(1−1/N) + γ·Φ⁻¹(1−1/(N·e)))`, com γ ≈ 0,5772 (Euler-Mascheroni) e V[SR] a variância dos Sharpes das tentativas;
   - `DSR = PSR(SR₀)`, a probabilidade de o Sharpe verdadeiro superar SR₀.
3. **Probabilidade de overfitting (PBO).** Divide a amostra em blocos, combina metade para escolher a melhor configuração e mede com que frequência ela fica abaixo da mediana na outra metade.[^pbo]

## O que isso exige na prática
- **Registrar todas as tentativas**, inclusive as descartadas. Sem N, não há como deflacionar.
- Preferir ideias com **razão econômica** prévia (quem paga o prêmio e por quê) a padrões achados nos dados.
- Desconfiar de estratégias com muitos parâmetros e Sharpe alto em amostra curta.

Implementação: `expected_max_sharpe` e `deflated_sharpe` em [`quant.py`](../codigo/quant.py).

[^hlz2016]: Harvey, Liu e Zhu (2016), *Review of Financial Studies* 29(1).
[^bl2014]: Bailey e López de Prado (2014), *Journal of Portfolio Management* 40(5).
[^pbo]: Bailey, Borwein, López de Prado e Zhu (2017), *Journal of Computational Finance*.
