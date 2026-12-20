---
type: Trading Rule
title: "O KVA e o debate de Modigliani-Miller: cobre o capital, mas saiba o que está cobrando"
description: "Praticantes cobram o retorno exigido pelos acionistas (por exemplo, 15%) sobre o capital incremental. A teoria diz que mais capital torna o banco menos arriscado e baixa o custo marginal do capital. Use o KVA como alocação, não como verdade econômica."
tags: [kva, capital, modigliani-miller, hurdle-rate, alocacao]
x-wiki-asset-class: [derivativos-geral]
x-wiki-trade-types: [compensacao-central, hedge-de-cva]
x-wiki-book-section: "9.3"
sources:
  - id: hull2022
    resource: ../../fontes/hull-2022-options-futures-derivatives.md
    title: "Hull (2022), seção 9.3"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# O KVA e o debate de Modigliani-Miller: cobre o capital, mas saiba o que está cobrando

> **Regra:**
> - Calcule o capital incremental da operação (contraparte via SA-CCR ou IMM, CVA via BA ou SA-CVA, mercado, operacional) ao longo da vida.
> - Se cobrar KVA, deixe **explícita** a taxa usada: é uma decisão de **alocação de capital escasso**, não um custo econômico inevitável.
> - Prefira estruturas que **economizem capital** (compensação central, colateral, netting, hedges reconhecidos) quando o custo de capital for relevante.

## Por que funciona (e o debate)
- **Praticante:** o capital ficou mais caro depois da crise; os acionistas exigem 15%; cada operação precisa render isso sobre o capital que consome.[^hull2022]
- **Economista:** a forma de financiar não muda o valor (Modigliani-Miller, 1958 e 1963). Mais capital reduz o risco do banco e os retornos exigidos por acionistas e credores. O custo **marginal** do capital é baixo.

## Ressalvas
- O KVA é o mais complexo dos XVAs: às vezes é preciso modelar a carteira inteira para achar o capital incremental.
- As regras de capital mudam por jurisdição e com o tempo (por exemplo, o α do SA-CCR em alguns casos). Veja as [referências](../../fontes/referencias-xva-e-regulacao.md).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Compensação central (CCP) contra bilateral](../../trades/compensacao-central.md), [Hedge de CVA](../../trades/hedge-de-cva.md)
<!-- /trades:auto -->

[^hull2022]: Hull (2022), seção 9.3.
