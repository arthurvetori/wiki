---
type: Concept
title: "Information ratio (IR)"
description: "Retorno médio dividido pela volatilidade (ou pelo tracking error, se for ativo); é a métrica principal dos backtests do livro."
tags: [metrica, risco-retorno, sharpe]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Information ratio (IR)

**Definição:** o IR é o **retorno médio anualizado ÷ a volatilidade anualizada**. Para retorno ativo, é o excesso sobre o benchmark ÷ o tracking error. É parecido com o Sharpe (que desconta a taxa livre de risco).

**Como ler os números do livro:**
- IR ~0,4 é fraco para operar sozinho (valuation em FX com termos de troca).
- IR ~0,8–1,0 já é operável (momentum de 1 mês, sazonais).
- IR acima de 1,3 é muito bom (risk parity em EMFX: 1,31; linkers: 1,62).

Os backtests do livro **não** incluem custos de transação, então o IR real é menor.
