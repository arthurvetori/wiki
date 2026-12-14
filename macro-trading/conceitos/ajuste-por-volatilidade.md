---
type: Concept
title: "Ajuste por volatilidade"
description: "Ranquear sinais e ponderar posições pela volatilidade para que cada ativo contribua com o mesmo risco; melhorou quase todas as estratégias do livro."
tags: [volatilidade, sizing, risco]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Ajuste por volatilidade

**Definição:** o ajuste é usado em dois pontos:
1. **No sinal:** divide-se o sinal pela volatilidade (por exemplo, carry/vol, retorno/vol para momentum).
2. **No peso:** o tamanho da posição é inversamente proporcional à volatilidade realizada (por exemplo, de 1 ano), para que cada moeda contribua com o mesmo risco.

**Por que importa:** no livro, o ajuste por vol melhorou o carry, o momentum e os hedges, e é o padrão das cestas "4 contra 4". Para ranquear moedas, a **vol implícita** é melhor que a realizada.
