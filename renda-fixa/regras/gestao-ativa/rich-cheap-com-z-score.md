---
type: Trading Rule
title: "Rich/cheap: z-score contra a curva ajustada, com cuidado de liquidez"
description: "Títulos com yield anormal em relação à curva ajustada de títulos parecidos tendem a voltar. Use o z-score do desvio, neutralize a duration (e a inclinação) e descarte desvios explicados por liquidez, CTD ou efeito benchmark."
tags: [valor-relativo, rich-cheap, z-score, liquidez, ctd]
x-wiki-asset-class: [renda-fixa]
x-wiki-trade-types: [rich-cheap]
x-wiki-book-section: "8.2.1"
sources:
  - id: martellini2003
    resource: ../../fontes/martellini-2003-fixed-income-securities.md
    title: "Martellini, Priaulet & Priaulet (2003), seção 8.2.1"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Rich/cheap: z-score contra a curva ajustada, com cuidado de liquidez

> **Regra:**
> 1. Ajuste a curva com ativos **homogêneos** (mesmo emissor, rating ou setor, e liquidez parecida).
> 2. Calcule o spread (yield de mercado − yield teórica) de cada título e o seu **z-score** em 30, 60 ou 90 dias úteis.
> 3. Compre os mais baratos e venda os mais caros, com a posição **$duration-neutra** e, de preferência, neutra também em inclinação e curvatura (durations de Nelson-Siegel).
> 4. Defina a regra de saída **antes** de entrar.

## Os riscos que o livro aponta
- **Taxa:** a $duration-neutralidade só protege de choques paralelos pequenos. Meça inclinação e curvatura.
- **Liquidez:** um título ilíquido pode parecer barato e **nunca** voltar. Títulos muito líquidos (CTD de futuros, benchmarks) podem parecer caros por bons motivos. Quem está vendido corre risco de **aperto** (squeeze) para recomprar.
- **Operacional:** erros de preço e títulos com opção tratados como se não tivessem.[^martellini2003]

## Ressalvas
- As arbitragens "puras" (título contra strips) costumam ser pequenas e curtas demais para explorar.
- O z-score assume que o spread reverte. Mudanças estruturais (nova emissão, inclusão em índice) quebram isso.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Valor relativo rich/cheap (contra a curva ajustada)](../../trades/rich-cheap.md)
<!-- /trades:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), seção 8.2.1.
