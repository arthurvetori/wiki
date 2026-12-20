---
type: Trade Type
title: "Riding the yield curve (rolar pela curva)"
description: "Comprar um título mais longo que o horizonte de investimento e vendê-lo antes do vencimento, ganhando o roll-down se a curva positiva não mudar."
tags: [roll-down, carry, curva-positiva, timing]
x-wiki-asset-class: [renda-fixa]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Riding the yield curve (rolar pela curva)

**Mecânica (cap. 8.1.1):** com a curva **crescente** e **estável**, um título "desliza" para prazos mais curtos, de yield menor, e ganha preço. No exemplo do livro, quem tem caixa por 1 ano compra um título de 5 anos e o vende depois de 1 ano: retorno total de ~6,6% contra 3,9% do papel de 1 ano, se a curva não mudar.[^martellini2003]

**Riscos:**
- Se as taxas sobem, o ganho some e o retorno pode ficar **abaixo** do título de prazo igual ao horizonte (risco de ganho de capital).
- Comprar mais **curto** que o horizonte gera **risco de reinvestimento**.

**Relação:** é o lado "carry e roll-down" da curva. Veja [carry](../../macro-trading/conceitos/carry.md) e [Curva inclinada paga para ficar na ponta longa](../../macro-trading/regras/curva/curva-inclinada-paga-ponta-longa.md).

## Regras que usam este trade

<!-- regras:auto -->
* [Faça riding the curve só com curva positiva e sem alta de juros à vista](../regras/gestao-ativa/riding-so-com-curva-positiva-e-estavel.md) - Comprar mais longo que o horizonte rende o roll-down se a curva não mudar. Se as taxas subirem, o ganho vira perda e o retorno pode ficar abaixo do papel do prazo exato.
<!-- /regras:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003).
