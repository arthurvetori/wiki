---
type: Trade Type
title: "Comprado em crédito EM"
description: "Comprar bonds soberanos ou corporativos em USD (EMBI/CEMBI) ou vender proteção de CDS, apostando no fechamento do spread."
tags: [credito, embi, spread, cds]
x-wiki-asset-class: [em-credit]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Comprado em crédito EM

**O que é:** comprar **dívida externa** (em USD) de soberanos ou empresas EM, ou **vender proteção** de CDS. O ganho vem do **carry do spread** e do **fechamento do spread**.

## Momentos de compra no livro
- A primeira correção depois de um **programa do FMI**. A **primeira emissão depois de um default**. **2 a 3 dias depois do 2º rebaixamento abaixo de IG**. Depois do **1º upgrade para IG**.

## Regras que usam este trade

<!-- regras:auto -->
* [Abrace os defaults: compre a primeira emissão depois da reestruturação](../regras/em-credit/abracar-defaults.md) - Depois de um default, a alavancagem cai, a moeda fica barata e o prêmio exigido é alto; a primeira emissão pós-default quase sempre supera o índice. Antes do default, receba cupons na ponta curta e depois aposte na inversão.
* [Agências de rating: ignore, exceto na perda ou no ganho de grau de investimento](../regras/em-credit/agencias-de-rating-ig.md) - Mudanças de rating já estão no preço; mas venda na correção depois do 1º rebaixamento abaixo de IG, compre 2 a 3 dias depois do 2º, compre depois do 1º upgrade para IG e realize no 2º.
* [Crédito EM: opere o ciclo e saia quando a curva americana desinverter](../regras/em-credit/operar-ciclo-de-credito.md) - Não há compressão estrutural do EM HY (faixa de 250-500 bp); o ciclo segue o US HY. Saia de compras em crédito quando a curva americana inverter e depois desinverter, ou já na inversão se a crise vier de EM.
* [Programa do FMI: compre o crédito na primeira correção depois do anúncio](../regras/em-credit/programa-fmi-credito.md) - Os spreads abrem cerca de 130 bp em média nos 2 meses anteriores, estabilizam cerca de 15 dias antes, sobem mais 20-30 dias depois do anúncio e, em 150 dias, estão mais de 100 bp abaixo (mediana).
<!-- /regras:auto -->
