---
type: Trading Rule
title: "Rolar hedges longos com futuros curtos gera risco de caixa (Metallgesellschaft)"
description: "Um hedge de compromisso longo feito com futuros curtos rolados pode ser correto economicamente e ainda assim quebrar a empresa pelas chamadas de margem. Planeje a liquidez, não só o P&L."
tags: [stack-and-roll, margem, liquidez, metallgesellschaft]
x-wiki-asset-class: [derivativos-geral]
x-wiki-trade-types: [hedge-com-futuros]
x-wiki-book-section: "3"
sources:
  - id: hull2022
    resource: ../../fontes/hull-2022-options-futures-derivatives.md
    title: "Hull (2022), seção 3"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Rolar hedges longos com futuros curtos gera risco de caixa (Metallgesellschaft)

> **Regra:** antes de montar um *stack and roll*:
> 1. Simule as **chamadas de margem** em cenários adversos (o hedge perde em caixa **hoje**, e o ativo hedgeado só ganha no futuro).
> 2. Garanta **linhas de liquidez** e o apoio da diretoria e dos bancos **antes**.
> 3. Considere o risco de base da rolagem (contango e backwardation).

## Evidência: Metallgesellschaft (Hull, Business Snapshot 3.2)
A MG vendeu contratos de fornecimento de óleo e gasolina a preço fixo por 5 a 10 anos e hedgeou com futuros curtos rolados. O petróleo caiu, as chamadas de margem drenaram o caixa, a diretoria e os bancos se assustaram e desmontaram tudo: perda enorme, embora os contratos de longo prazo compensassem no futuro.[^hull2022]

## Ressalvas
- A rolagem também tem risco de base: a diferença entre os preços dos contratos na hora de rolar.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Hedge com futuros (curto ou comprado)](../../trades/hedge-com-futuros.md)
<!-- /trades:auto -->

[^hull2022]: Hull (2022), seção 3.
