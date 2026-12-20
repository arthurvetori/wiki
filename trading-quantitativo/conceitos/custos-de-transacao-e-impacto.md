---
type: Concept
title: "Custos de transação e impacto de mercado"
description: "Os componentes do custo (spread, impacto, comissão, aluguel), a lei da raiz quadrada do impacto e a execução ótima de Almgren-Chriss, que troca custo de impacto por risco de preço."
tags: [custos, impacto, almgren-chriss, execucao, raiz-quadrada, capacidade]
x-wiki-asset-class: [quant-acoes, quant-microestrutura]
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
# Custos de transação e impacto de mercado

## Componentes
| Componente | Ordem de grandeza (ações líquidas) | Escala com |
|---|---|---|
| Comissão e taxas | fração de bp | fixo |
| Meio spread | 1–5 bp em large caps, muito mais em small caps | liquidez |
| **Impacto** | depende do tamanho relativo da ordem | `√(Q/V)` |
| Aluguel (venda a descoberto) | 0,25% a.a. em ações fáceis, dezenas de % nas difíceis | demanda por aluguel |

## Lei da raiz quadrada
Empiricamente, o impacto de uma ordem de tamanho Q num ativo com volume diário V e volatilidade diária σ é aproximadamente `custo ≈ Y·σ·√(Q/V)`, com Y da ordem de 1.[^bouchaud] Consequência: dobrar o tamanho aumenta o custo por ação em ~41%. A **capacidade** de uma estratégia é o ponto onde o custo marginal come o alfa.

## Execução ótima (Almgren-Chriss)
Quem precisa vender X ações até T escolhe entre vender rápido (impacto alto, risco de preço baixo) e devagar (o contrário). Com impacto temporário linear η e aversão a risco λ, a trajetória ótima de estoque é:[^ac2000]

`x(t) = X · sinh(κ(T−t)) / sinh(κT)`, com `κ ≈ √(λσ²/η)`.

- λ → 0: venda uniforme (TWAP).
- λ alto: vende muito no começo.

## Evidência sobre custos de anomalias
Novy-Marx e Velikov (2016): estratégias com giro mensal abaixo de 50% em geral sobrevivem aos custos; acima disso, poucas.[^nmv] Frazzini, Israel e Moskowitz (2018), com ordens reais de uma grande gestora, acham custos menores que as estimativas acadêmicas, o que indica mais capacidade para os fatores lentos.[^fim]

Implementação: `square_root_impact` e `almgren_chriss_trajectory` em [`quant.py`](../codigo/quant.py).

[^bouchaud]: Bouchaud et al. (2018), *Trades, Quotes and Prices*.
[^ac2000]: Almgren e Chriss (2000), *Journal of Risk* 3(2).
[^nmv]: Novy-Marx e Velikov (2016), *Review of Financial Studies* 29(1).
[^fim]: Frazzini, Israel e Moskowitz (2018), working paper.
