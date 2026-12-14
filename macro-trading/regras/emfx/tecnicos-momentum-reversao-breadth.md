---
type: Trading Rule
title: "Técnicos: momentum de 1 mês, reversão em 3 anos e breadth"
description: "Momentum de curto prazo ajustado por vol funciona (IR ~0,86); em 3 anos prevalece a reversão à média; breadth (dias de alta menos dias de baixa) mantém você do lado certo."
tags: [momentum, reversao-a-media, breadth, tecnica, cta]
x-wiki-asset-class: [emfx]
x-wiki-trade-types: [momentum-fx]
x-wiki-book-section: "4.8"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 4.8"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Técnicos em EMFX

> **Regra:** não opere FX só com fundamentos.
> 1. **Momentum de curto prazo (1 mês)**, **ajustado por volatilidade**, funciona. O long-only tem IR maior que o long-short.
> 2. Em **3 anos**, aparece **reversão à média**. Combine as duas coisas.
> 3. **Breadth**: com breadth melhorando, fique comprado em EMFX. Com breadth piorando, fique vendido.

## Evidência
- Em todas as versões testadas, momentum de 1 mês (ou 3 meses) foi o melhor. O ajuste por vol melhorou todas as estratégias. O IR chegou a ~**0,86**, mas com drawdowns relevantes, e os melhores anos foram antes de 2008.
- O momentum long-only e o long-short têm **correlação negativa** nos drawdowns (2008, 2014). Combinar os dois melhora o resultado.
- Momentum de 3 anos: o long-only fica negativo, ou seja, há reversão. Não dá para operar sozinho.
- Breadth (média móvel de dias de alta menos dias de baixa de todas as moedas EM): não antecipa viradas, mas mantém o investidor do lado certo. 2010–2016 andou de lado.

## Veja também
- [Momentum](../../conceitos/momentum.md)
- [Trade: momentum em FX](../../trades/momentum-fx.md)

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Momentum em FX](../../trades/momentum-fx.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 4.8.
