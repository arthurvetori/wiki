---
type: Trading Rule
title: "Teste do VIX: o mercado de juros é EM ou DM?"
description: "Se os juros sobem com a aversão a risco ou com o CDS (acima de ~100 bp), trate o país como EM; se caem, trate como DM."
tags: [classificacao, vix, cds, correlacao]
x-wiki-asset-class: [em-rates]
x-wiki-trade-types: [receiver, payer]
x-wiki-book-section: "6.1"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 6.1"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Teste do VIX: o mercado de juros é EM ou DM?

> **Regra:** classifique um mercado de juros pela **correlação entre o swap de 5 anos e o VIX** (ou o CDS do país). **Correlação positiva** (juros sobem com aversão a risco) indica **EM de verdade**, com componente de crédito e de FX. **Negativa** indica comportamento de **DM** (BC capaz de fazer política anticíclica).

## Classificação do livro (fim de 2018)
- **Se comportam como DM:** Coreia, China (correlação negativa com o CDS), Rep. Tcheca, Tailândia, Chile, Filipinas, Israel, Taiwan, Índia.
- **EM clássicos:** Brasil, Turquia, África do Sul, Colômbia, Indonésia, Rússia.
- **Limiar de CDS:** ~**100 bp** no CDS de 5 anos. Acima disso, os juros locais andam junto com o CDS.
- **Atenção ao Chile:** a discussão sobre uma nova Constituição (fim de 2019) pode tirar o caráter de porto seguro dos juros chilenos.

## Por que importa
- Em EM de verdade, aversão a risco → moeda mais fraca → expectativa de inflação maior e medo de alta de emergência → juros **sobem**, ao contrário de DM.
- (Na crise grega, a parte de crédito dos bonds gregos explodiu. Isso pegou de surpresa traders de DM, mas seria familiar para traders de EM.)

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Receiver (receber juros)](../../trades/receiver.md), [Payer (pagar juros)](../../trades/payer.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 6.1.
