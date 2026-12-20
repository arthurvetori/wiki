---
type: Concept
title: "Comparativo de modelos de juros: equilíbrio contra arbitragem, um contra vários fatores"
description: "Modelos de taxa curta de equilíbrio (Vasicek, CIR) contra modelos de arbitragem calibrados à curva (Ho-Lee, Hull-White, BDT, HJM), e de um contra vários fatores: o que cada um acerta e o que custa."
tags: [modelos, vasicek, cir, ho-lee, hull-white, bdt, hjm, trade-offs]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Comparativo de modelos de juros

**Para que servem:** precificar e hedgear instrumentos cujos fluxos dependem de **taxas futuras** (callables, caps, swaptions, MBS). O preço de um título sem opção não precisa de modelo: basta a [curva zero](../conceitos/curva-zero.md).[^martellini2003]

## O checklist empírico (cap. 3 e 12.2)
Um bom modelo deveria respeitar os fatos estilizados: taxas não negativas, reversão à média, vol curta maior que a longa, correlação imperfeita entre prazos e de 2 a 3 fatores. Veja [estrutura a termo](../conceitos/estrutura-a-termo.md).

## As duas famílias

| | **Equilíbrio / fatores** (Vasicek, CIR, Longstaff-Schwartz) | **Arbitragem** (Ho-Lee, Hull-White, BDT, HJM) |
|---|---|---|
| Ponto de partida | dinâmica da taxa curta com parâmetros constantes | a curva de **hoje** é dada; o modelo é calibrado para reproduzi-la |
| Fita a curva atual? | **não** (só por acaso) | **sim**, por construção |
| Uso | entender a dinâmica, cenários, ALM | **apreçamento de derivativos** (o preferido dos praticantes) |
| Problema | um título sem opção sai com preço "errado" | parâmetros dependentes do tempo; podem gerar dinâmica estranha no futuro |

## Um fator contra vários

| | Um fator (taxa curta) | Dois ou três fatores |
|---|---|---|
| Ideia | toda a curva depende só da taxa curta | nível, inclinação etc. com fontes de risco separadas |
| Prós | simples; fórmulas fechadas (Vasicek, CIR, HW); árvores recombinantes | descreve melhor a curva real; preços de produtos de spread (CMS spread, curve options) |
| Contras | **todas as taxas perfeitamente correlacionadas**: os títulos ficam redundantes; erra produtos que dependem da forma da curva | poucas fórmulas fechadas; **calibração pesada** com muitos parâmetros |

## Os principais modelos

| Modelo | Dinâmica | Taxas negativas? | Fórmula fechada | Página |
|---|---|---|---|---|
| Vasicek (1977) | `dr = a(b − r)dt + σdW` (normal, reverte à média) | **sim** | zero-cupons e opções | [Vasicek e CIR](vasicek-e-cir.md) |
| CIR (1985) | `dr = a(b − r)dt + σ√r dW` | não | zero-cupons | [Vasicek e CIR](vasicek-e-cir.md) |
| Ho-Lee (1986) | `dr = θ(t)dt + σdW` (aditivo, sem reversão) | sim | sim | [Árvore binomial de juros](arvore-binomial-de-juros.md) |
| Hull-White (1990) | `dr = [θ(t) − a r]dt + σdW` | sim | sim; árvore trinomial | [Árvore binomial de juros](arvore-binomial-de-juros.md) |
| Black-Derman-Toy | log-normal na taxa curta | não | não (árvore) | [Árvore binomial de juros](arvore-binomial-de-juros.md) |
| HJM (1992) | modela toda a curva de **forwards**; condição de drift sem arbitragem | depende | em casos markovianos | — |
| Black (1976) | não é modelo de curva: cada forward é lognormal | — | caps, floors, swaptions | [Black-76](black-76-caps-swaptions.md) |

O livro observa que os casos **markovianos** do HJM (que viram árvores recombinantes) têm grande interesse prático, porque são implementáveis sem muita complexidade numérica.[^martellini2003]

## Como escolher
- **Vanillas de juros (caps, swaptions):** Black-76 com a vol de mercado (o padrão de cotação).
- **Callables, putables, Bermudas simples:** árvore de um fator calibrada à curva (Ho-Lee, HW, BDT).
- **Produtos que dependem da forma da curva ou com caminho (MBS):** vários fatores e Monte Carlo.
- **ALM e cenários de longo prazo:** modelos de equilíbrio com parâmetros plausíveis.

A mesma lógica de trade-offs vale para as opções em geral: veja o [comparativo de modelos de opções](../../opcoes/modelos/comparativo-de-modelos.md).

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), cap. 12.
