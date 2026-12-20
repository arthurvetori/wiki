---
type: Concept
title: "Estrutura a termo: fatos empíricos e teorias clássicas"
description: "Cinco fatos estilizados da curva (taxas positivas, reversão à média, correlação imperfeita, vol curta maior que a longa, três fatores explicam mais de 95%) e as teorias de expectativas, prêmio de risco e segmentação."
tags: [estrutura-a-termo, fatos-estilizados, expectativas, preferred-habitat, segmentacao]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Estrutura a termo: fatos e teorias

## Formatos
A curva pode ser **quase plana**, **crescente**, **decrescente** (invertida) ou **com corcova**.[^martellini2003]

## Fatos estilizados (cap. 3)
1. As taxas **não são negativas**. O livro é de 2003, antes dos juros negativos na Europa e no Japão.
2. As taxas **revertem à média**.
3. As variações de prazos diferentes **não são perfeitamente correlacionadas**.
4. A **vol das taxas curtas é maior** que a das longas.
5. **Três fatores** (nível, inclinação e curvatura) explicam **mais de 95%** das variações da curva. Veja [nível, inclinação e curvatura](../../macro-trading/conceitos/nivel-inclinacao-curvatura.md).

Esses fatos são o "checklist" que um bom [modelo de juros](../modelos/comparativo-de-modelos-de-juros.md) precisa respeitar.

## Teorias clássicas
| Teoria | Ideia | Implicação |
|---|---|---|
| **Expectativas pura** | forwards = taxas curtas futuras esperadas | curva crescente ⇒ mercado espera alta |
| **Prêmio de risco pura** (prêmio de liquidez, *preferred habitat*) | as taxas longas embutem um prêmio por risco ou por sair do "habitat" preferido | curva pode ser crescente mesmo sem alta esperada |
| **Segmentação de mercado** | cada prazo tem oferta e demanda próprias, sem ligação entre si | explica distorções locais, mas não a correlação entre prazos |
| **Expectativas viesadas** (integração) | expectativas **mais** prêmio | a visão mais aceita |

**Evidência:** a teoria das expectativas pura é rejeitada pelos dados. A mistura de expectativas e prêmio de risco variável explica melhor. A seção de macro-trading traz a literatura (Campbell-Shiller, Cochrane-Piazzesi) em [hipótese das expectativas](../../macro-trading/conceitos/hipotese-das-expectativas.md) e mostra [como medir o prêmio de prazo](../../macro-trading/conceitos/medir-term-premium.md).

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), cap. 3.
