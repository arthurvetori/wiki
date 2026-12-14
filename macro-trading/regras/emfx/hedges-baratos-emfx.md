---
type: Trading Rule
title: "Hedges baratos: moedas voláteis, com beta alto e carry baixo"
description: "As melhores moedas para hedge têm beta maior que 1 ao risco global e carry baixo ou negativo; uma cesta das 3 mais baratas protege o índice EMFX."
tags: [hedge, beta, carry-negativo, huf, sek]
x-wiki-asset-class: [emfx]
x-wiki-trade-types: [hedge-fx]
x-wiki-book-section: "4.2"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 4.2"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Hedges baratos para EMFX

> **Regra:** para fazer hedge de uma carteira EMFX, venda moedas **voláteis**, com **beta alto ao risco global** e **carry baixo ou negativo**. Ajuste o carry de cada candidata pelo beta ao índice EMFX e use uma **cesta das 3 mais baratas** para diluir o risco idiossincrático.

## Exemplo do livro
- **Dezembro de 2018:** as candidatas mais interessantes (beta acima de 1 e carry negativo) eram **HUF e SEK**, com EUR e CZK como complemento. Em 2019 essa cesta caiu em média **3,4%** no spot, contra −0,4% do índice EMFX ajustado por vol. Foi um grande ano para o hedge, sem contar o carry positivo.

## Evidência sistemática
- Comprado no índice EMFX com hedge na cesta das 3 mais baratas: o resultado anda de lado (2010–13, 2015–18) ou ganha (2013–15). Não enriquece ninguém, mas o hedge funciona.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Hedge de carteira EMFX](../../trades/hedge-fx.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seção 4.2.
