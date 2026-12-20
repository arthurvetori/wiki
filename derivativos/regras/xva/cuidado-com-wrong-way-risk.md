---
type: Trading Rule
title: "Cuidado com o wrong-way risk: a exposição sobe quando o default fica mais provável"
description: "O cálculo padrão de CVA supõe independência entre exposição e default. Quando os dois são positivamente correlacionados (wrong-way), a CVA real é maior; ajuste o modelo, cobre mais ou evite a operação."
tags: [wrong-way-risk, cva, correlacao, contraparte]
x-wiki-asset-class: [derivativos-geral]
x-wiki-trade-types: [hedge-de-cva, cds, colateralizacao-csa]
x-wiki-book-section: "24.7"
sources:
  - id: hull2022
    resource: ../../fontes/hull-2022-options-futures-derivatives.md
    title: "Hull (2022), seção 24.7"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Cuidado com o wrong-way risk: a exposição sobe quando o default fica mais provável

> **Regra:** antes de fechar uma operação, pergunte: **quando eu tiver muito a receber dessa contraparte, ela estará mais perto de quebrar?** Se sim, a CVA padrão subestima o risco. Use modelos com dependência entre exposição e default, cobre um prêmio ou reduza o limite.

## Exemplos típicos
- Comprar proteção de CDS de um vendedor **correlacionado** com a entidade de referência (por exemplo, um banco do mesmo país).
- Um swap em que a empresa paga em moeda forte e se endivida nela: uma desvalorização aumenta a exposição **e** piora o crédito da empresa.
- Colateral em títulos do próprio país ou grupo da contraparte.
- **Right-way risk:** o contrário, com a exposição alta quando a contraparte está forte (por exemplo, o hedge de um produtor que ganha quando o seu produto sobe).

## Por que funciona
A CVA é `Σ qᵢvᵢ`, com `vᵢ` calculado como se fosse independente do default. Correlação positiva faz a perda condicional ao default ser maior que a média.[^hull2022]

## Ressalvas
- Os modelos de wrong-way risk são complexos e difíceis de calibrar. Muitas vezes usa-se um multiplicador ou um cenário de estresse.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Hedge de CVA](../../trades/hedge-de-cva.md), [Credit default swap (CDS)](../../trades/cds.md), [Colateralização via CSA](../../trades/colateralizacao-csa.md)
<!-- /trades:auto -->

[^hull2022]: Hull (2022), seção 24.7.
