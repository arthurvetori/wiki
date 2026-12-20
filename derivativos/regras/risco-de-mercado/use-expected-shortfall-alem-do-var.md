---
type: Trading Rule
title: "Use expected shortfall além do VaR"
description: "O VaR diz o limite de perda com X% de confiança, mas nada sobre o tamanho da cauda, e não é subaditivo. O ES (perda média além do VaR) corrige as duas coisas e é o padrão de Basileia para risco de mercado."
tags: [var, expected-shortfall, risco-de-mercado, cauda]
x-wiki-asset-class: [derivativos-geral]
x-wiki-trade-types: [hedge-com-futuros]
x-wiki-book-section: "22"
sources:
  - id: hull2022
    resource: ../../fontes/hull-2022-options-futures-derivatives.md
    title: "Hull (2022), seção 22"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Use expected shortfall além do VaR

> **Regra:** reporte o **ES** junto com (ou no lugar do) VaR, faça **backtesting** das exceções e complemente com **estresse**.

## Por que funciona
- O VaR ignora o que acontece além do percentil: duas carteiras com o mesmo VaR podem ter caudas muito diferentes.
- O VaR pode **penalizar a diversificação** (não é subaditivo). O ES é uma medida de risco coerente.
- Basileia (FRTB) adotou o ES de 97,5% para o risco de mercado.[^hull2022]

## Ressalvas
- O ES é mais difícil de validar por backtesting (depende de poucos pontos na cauda).
- Ambos dependem da janela histórica ou do modelo de volatilidade (EWMA, GARCH). Veja [VaR e ES](../../conceitos/var-e-expected-shortfall.md).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Hedge com futuros (curto ou comprado)](../../trades/hedge-com-futuros.md)
<!-- /trades:auto -->

[^hull2022]: Hull (2022), seção 22.
