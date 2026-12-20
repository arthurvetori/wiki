---
type: Concept
title: "Securitização e a crise de 2007"
description: "Empréstimos viraram tranches de ABS e depois de ABS CDOs com rating AAA. Correlação de default subestimada, incentivos de curto prazo e originação frouxa levaram à crise e às regras que hoje geram MVA e KVA."
tags: [securitizacao, abs, cdo, crise-2007, subprime, regulacao]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Securitização e a crise de 2007

## Como funcionava (cap. 8)
- Bancos empacotavam empréstimos (hipotecas, carros, cartões) em **ABS** com **tranches**: sênior, mezanino e equity. As perdas atingem primeiro a equity.
- Tranches mezanino de vários ABS eram reempacotadas em **ABS CDOs**, que criavam novas tranches "AAA". Um AAA de ABS CDO é **muito mais arriscado** que um AAA de ABS, porque perdas moderadas no ativo subjacente zeram as mezanino.[^hull2022]

## O que deu errado
- Crédito fácil, juros baixos e *teaser rates*: muitos tomadores não conseguiram pagar quando a taxa subiu.
- **Quem originava não ficava com o risco:** os padrões de concessão afrouxaram.
- **Correlação de default subestimada:** o risco das tranches sênior depende muito da correlação.
- Ratings AAA com yield maior que outros AAA atraíram compradores. A remuneração focada no curto prazo ignorou a bolha.
- A queda dos preços dos imóveis gerou patrimônio negativo, mais defaults e mais queda.

## Consequências regulatórias
Mais capital, regras de liquidez, **compensação central obrigatória** dos derivativos padrão e **margem inicial bilateral** nos demais. Isso deu origem ao [MVA](../xva/mva.md) e ao [KVA](../xva/kva.md). Veja também a [AIG e os gatilhos de rebaixamento](../regras/xva/colateral-nao-zera-exposicao.md).

Para MBS e ABS em detalhe, veja [MBS e ABS](../../renda-fixa/conceitos/mbs-e-abs.md).

[^hull2022]: Hull (2022), cap. 8.
