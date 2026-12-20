---
type: Concept
title: "DVA (debit valuation adjustment)"
description: "DVA é o valor presente do ganho do banco com a possibilidade do próprio default: Σ q*_i·v*_i, calculado pela exposição negativa esperada. Torna os preços simétricos entre as partes, mas faz o banco 'ganhar' quando o seu crédito piora."
tags: [dva, risco-proprio, contraparte, simetria, contabilidade]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
  - id: xva-refs
    resource: ../fontes/referencias-xva-e-regulacao.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# DVA (debit valuation adjustment)

## Definição (cap. 9.1)
`DVA = Σᵢ q*ᵢ·v*ᵢ`, onde `q*ᵢ` é a probabilidade de default **do banco** no intervalo e `v*ᵢ` é o VP da perda da **contraparte** (ganho do banco) se o banco quebrar. Usa a **ENE** (exposição negativa esperada). Com os dois ajustes, o valor do portfólio é `f_nd − CVA + DVA`.[^hull2022]

## Por que existe
Derivativos são **jogos de soma zero**. Se a contraparte fica pior por causa do risco de o banco quebrar, o banco (ou os seus credores) fica melhor: no default, ele deixa de honrar contratos que valem negativo para ele.

**Sem DVA, as partes não fecham negócio.** No exemplo do livro, X e Y negociam um swap sem colateral com taxa justa de 2,2%. Levando em conta só o risco do outro, X aceita pagar 2,1% e Y quer receber 2,35%. Com DVA, os dois valorizam os fluxos da mesma forma.

## O efeito contraintuitivo
Se o crédito do banco **piora**, `q*` sobe, o DVA sobe e o portfólio "vale mais". Se o crédito melhora, o portfólio vale menos. Veja [O DVA faz o banco ganhar quando o seu crédito piora](../regras/xva/dva-ganha-com-a-propria-piora.md).

## Na prática
- O DVA é reconhecido na contabilidade (valor justo), mas é **excluído do capital regulatório**: o lucro com a própria piora não pode virar capital.
- É difícil de hedgear: o banco não pode vender proteção sobre si mesmo. Na prática, usa-se CDS de bancos parecidos, com risco de base.
- Hull chama de **DVA2** o benefício análogo na **dívida** do banco. É um dos argumentos contra cobrar o custo médio de captação no [FVA](fva.md).

[^hull2022]: Hull (2022), seções 9.1, 9.2 e 24.7.
