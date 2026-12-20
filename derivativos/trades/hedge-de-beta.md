---
type: Trade Type
title: "Hedge e ajuste de beta com futuros de índice"
description: "Vender futuros de índice para zerar (ou reduzir) o risco sistemático de uma carteira de ações, mantendo a seleção de papéis. Também serve para aumentar o beta sem comprar ações."
tags: [beta, futuros-de-indice, hedge, alfa-portatil]
x-wiki-asset-class: [derivativos-geral]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Hedge e ajuste de beta com futuros de índice

**Montagem (cap. 3):** contratos = `(β* − β)·V_carteira / (preço do futuro × multiplicador)`. Com β* = 0, a carteira fica com o **alfa** (retorno acima do previsto pelo CAPM) mais a taxa livre de risco. No exemplo do livro, uma carteira de US$ 5,05 milhões com β = 1, contra futuros de 1.010 × 250, exige **20 contratos**.[^hull2022]

**Riscos:** o beta estimado muda com o tempo. A carteira não é o índice (risco residual). E é preciso rolar os futuros.

## Regras que usam este trade

<!-- regras:auto -->
* [O hedge ótimo não é 1:1: use a razão de mínima variância](../regras/hedge/hedge-otimo-nao-e-um-para-um.md) - Quando o ativo hedgeado não é exatamente o do futuro, a razão que minimiza a variância é ρσS/σF. Hedgear 1:1 deixa risco desnecessário; o risco de base sempre sobra.
* [Replicação dinâmica falha em saltos: portfolio insurance em 1987](../regras/risco-de-mercado/replicacao-dinamica-falha-em-saltos.md) - Criar puts sintéticas vendendo ações ou futuros quando o mercado cai funciona em mercados contínuos e quebra em quedas abruptas, quando todos tentam vender ao mesmo tempo. Para proteção contra cauda, compre opções.
<!-- /regras:auto -->

[^hull2022]: Hull (2022).
