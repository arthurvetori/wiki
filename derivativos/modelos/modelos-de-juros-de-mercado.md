---
type: Concept
title: "Modelos de juros de mercado: Black, HJM e LMM"
description: "Black (1976) é o padrão para opções de juros vanilla, mas cada versão (bond, cap, swaption) é inconsistente com as outras. HJM e LMM modelam a curva forward inteira com volatilidade livre; o LMM calibra fácil a caps e swaptions, mas exige Monte Carlo."
tags: [modelos, black-76, hjm, lmm, bgm, caps, swaptions, mbs]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Modelos de juros de mercado: Black, HJM e LMM

## Black para opções de juros (cap. 29)
A variável subjacente é **lognormal no vencimento** da opção: o preço do título (bond option), cada taxa forward (caplet) ou a taxa swap (swaption). O Black calcula o payoff esperado supondo o valor esperado igual à forward e desconta à taxa zero de hoje, o que é correto pelo numerário adequado. Veja [Black-76](../../renda-fixa/modelos/black-76-caps-swaptions.md).

**Limitação:** as versões **não são consistentes** entre si. Se os preços de títulos são lognormais, as taxas e as taxas swap não são; se as taxas são lognormais, os preços não são. E o Black não serve para swaptions **americanas** ou Bermudas.[^hull2022]

## HJM (cap. 33)
Modela toda a curva de **forwards instantâneas**. Sem arbitragem, o **drift fica determinado pelas volatilidades**: o usuário só escolhe a estrutura de vol. A maioria das versões não é markoviana, então não vira árvore recombinante e exige **Monte Carlo**.

## LMM / BGM
Modela as **forwards discretas** (as que definem os caplets). Duas vantagens sobre o HJM: (1) trabalha com taxas observáveis; (2) **calibra fácil** a caps e swaptions europeias. A desvantagem é a mesma: sem árvore recombinante, roda em Monte Carlo e é caro.

## Uso
- **MBS de agências** (CMOs, IOs, POs): dependem fortemente do caminho e são candidatos naturais a HJM e LMM com Monte Carlo. Veja [MBS](../../renda-fixa/conceitos/mbs-e-abs.md).
- **Bermudas:** Monte Carlo com Longstaff-Schwartz ou modelos de taxa curta em árvore ([Hull-White](../../renda-fixa/modelos/arvore-binomial-de-juros.md)).

[^hull2022]: Hull (2022), caps. 29 e 33.
