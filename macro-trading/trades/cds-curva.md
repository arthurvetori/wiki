---
type: Trade Type
title: "Curva de CDS (steepener e flattener de crédito)"
description: "Posições na inclinação da curva de CDS ou de bonds de um país; o sinal do steepener se inverte com o CDS de 1 ano entre 200 e 300 bp."
tags: [cds, curva-de-credito, inversao]
x-wiki-asset-class: [em-credit]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Curva de CDS (steepener e flattener de crédito)

**O que é:** operar a **inclinação** da curva de crédito (por exemplo, CDS 1s10s).
- Com risco baixo (CDS de 1 ano abaixo de ~200-300 bp), o steepener é **pessimista**. Acima disso, **otimista**.
- Perto do default, a curva **inverte** (todos os bonds pagam o mesmo preço na reestruturação). Antes disso, receba cupons na ponta muito curta.
- Venda proteção depois de picos em países **sem** curva invertida.

## Regras que usam este trade

<!-- regras:auto -->
* [Abrace os defaults: compre a primeira emissão depois da reestruturação](../regras/em-credit/abracar-defaults.md) - Depois de um default, a alavancagem cai, a moeda fica barata e o prêmio exigido é alto; a primeira emissão pós-default quase sempre supera o índice. Antes do default, receba cupons na ponta curta e depois aposte na inversão.
* [Curvas de crédito: o steepener muda de sinal com CDS de 1 ano em 200-300 bp](../regras/em-credit/curvas-de-credito-cds.md) - O steepener de CDS é pessimista abaixo de ~200-300 bp no CDS de 1 ano e otimista acima; vender crédito na inversão não funciona. Prefira vender proteção depois de picos em países sem curva invertida.
<!-- /regras:auto -->
