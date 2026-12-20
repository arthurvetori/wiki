---
type: Trading Rule
title: "CVA é do portfólio com a contraparte, não da operação"
description: "Por causa do netting, a CVA (e a DVA) só faz sentido no netting set inteiro. Uma operação nova pode aumentar ou reduzir a CVA: cobre o efeito incremental, simulado sobre as trajetórias já guardadas."
tags: [cva, netting, incremental, precificacao]
x-wiki-asset-class: [derivativos-geral]
x-wiki-trade-types: [hedge-de-cva, colateralizacao-csa]
x-wiki-book-section: "9.4, 24.7"
sources:
  - id: hull2022
    resource: ../../fontes/hull-2022-options-futures-derivatives.md
    title: "Hull (2022), seção 9.4, 24.7"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# CVA é do portfólio com a contraparte, não da operação

> **Regra:** ao precificar uma operação nova com uma contraparte:
> 1. Calcule a CVA e a DVA do **portfólio com a nova operação** menos as **sem ela** (efeito incremental).
> 2. Use as trajetórias de mercado já simuladas e guardadas: basta avaliar a operação nova em cada trajetória.
> 3. Operações que **reduzem** a exposição (desmontes, hedges da posição do cliente) têm CVA incremental **negativa** e podem ser oferecidas com desconto.

## Por que funciona
No default, o netting junta todas as operações numa só. Assim, a exposição (e a CVA) não é a soma das exposições das operações. No exemplo do livro, +10, +30 e −25 dão exposição de 40 sem netting e de 15 com netting.[^hull2022]

## Ressalvas
- O FVA pode ser calculado operação a operação (aproximadamente). O MVA na CCP é de portfólio, e o KVA pode exigir a carteira inteira do banco.
- Netting depende da validade jurídica do acordo em cada jurisdição.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Hedge de CVA](../../trades/hedge-de-cva.md), [Colateralização via CSA](../../trades/colateralizacao-csa.md)
<!-- /trades:auto -->

[^hull2022]: Hull (2022), seção 9.4, 24.7.
