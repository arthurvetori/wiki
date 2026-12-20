---
type: Trade Type
title: "Swaptions"
description: "Opção de entrar num swap: payer (pagar fixo) protege contra alta de juros; receiver (receber fixo) contra queda. Também replica a opção de call de títulos callable."
tags: [swaption, payer, receiver, opcoes-de-juros, callable]
x-wiki-asset-class: [renda-fixa]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Swaptions

**Definição (cap. 15.3):** o direito de entrar, numa data (europeia) ou em várias datas (Bermuda), num swap de prazo e taxa fixa `K` definidos.
- **Payer swaption:** direito de **pagar** fixo. Ganha se as taxas **sobem**.
- **Receiver swaption:** direito de **receber** fixo. Ganha se as taxas **caem**.[^martellini2003]

**Apreçamento:** Black-76 sobre a taxa swap forward, multiplicado pela **anuidade**. Veja [Black-76](../modelos/black-76-caps-swaptions.md). O smile é modelado com [SABR](../../opcoes/modelos/sabr.md). As Bermudas exigem um modelo de curva ([árvore](../modelos/arvore-binomial-de-juros.md) ou vários fatores).

**Usos:** hedgear uma dívida futura; dar ou vender a opção de cancelar um swap; hedgear ou replicar o call de um [callable](../conceitos/opcoes-embutidas-e-oas.md), pois o emissor de um callable está comprado numa receiver.

## Regras que usam este trade

<!-- regras:auto -->
* [Em títulos com opção, use OAS e duration efetiva (e fixe a premissa de vol)](../regras/risco/use-oas-e-duration-efetiva-em-callables.md) - Yield e duration modificada não servem para callables, putables e MBS. Compare pelo OAS e meça o risco pela duration e convexidade efetivas, sempre com a mesma premissa de volatilidade.
* [Use Black-76 para cotar vanillas e um modelo de curva calibrado para exóticos](../regras/derivativos-de-juros/black-76-para-cotar-modelo-de-curva-para-exoticos.md) - Black-76 é o padrão de cotação de caps, floors e swaptions, mas trata cada forward isoladamente. Para Bermudas, callables e produtos que dependem da forma da curva, use um modelo de arbitragem calibrado às vanillas.
<!-- /regras:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003).
