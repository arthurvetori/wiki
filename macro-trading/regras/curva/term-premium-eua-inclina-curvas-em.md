---
type: Trading Rule
title: "Alta do prêmio de prazo dos EUA inclina as curvas EM"
description: "Choques de juros dos EUA chegam aos emergentes sobretudo pelo prêmio de prazo, o que pesa mais na ponta longa local. Alta de UST puxada por prêmio e dólar forte é o pior cenário para receivers longos em EM."
tags: [curva, term-premium, spillover, ust, mercados-emergentes, bear-steepening]
x-wiki-asset-class: [em-rates]
x-wiki-trade-types: [steepener, hedge-ust, payer]
sources:
  - id: albagli2018
    resource: ../../fontes/albagli-et-al-2018-bis-wp719.md
    title: "BIS WP 719 (2018)"
  - id: caballero2023
    resource: ../../fontes/caballero-upper-2023-bis-wp1081.md
    title: "BIS WP 1081 (2023)"
  - id: acm2013
    resource: ../../fontes/adrian-crump-moench-2013-acm.md
    title: "Adrian, Crump & Moench (2013)"
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 6.17"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Alta do prêmio de prazo dos EUA inclina as curvas EM

> **Regra:** quando o Treasury longo sobe, separe a alta em **expectativa** e **prêmio de prazo** (com o modelo ACM, publicado pelo Fed de Nova York). Se a alta vem do **prêmio** e o **dólar está se valorizando**, espere contágio para a ponta longa dos juros locais em EM, com bear steepening. Reduza receivers longos, prefira [steepeners](../../trades/steepener.md) locais ou faça [hedge com UST](../../trades/hedge-ust.md).

## Por que funciona
- Nos emergentes, a política monetária dos EUA chega aos juros longos **sobretudo pelo prêmio de prazo**, não pelas expectativas de juros (nos desenvolvidos é o contrário).[^albagli2018]
- O prêmio de prazo é um fenômeno de ponta longa. Quando ele sobe, a curva local **inclina**, mesmo que o BC local não mude nada.
- A intervenção cambial segura a moeda, mas empurra o ajuste para os fluxos e para os títulos.[^albagli2018]

## Evidência
- BIS WP 719 (2018): efeitos da política dos EUA concentrados no prêmio de prazo dos emergentes.
- BIS WP 1081 (2023): em 30 altas bruscas do UST de 10 anos (2004–2022), o contágio para emergentes é mais provável quando a alta vem do prêmio de prazo e do dólar forte.[^caballero2023]
- Willer et al. (2020): os melhores steepeners locais combinam ciclo local de corte com UST se desvalorizando.[^willer2020]

## Ressalvas
- O BIS WP 814 (2019) acha o contrário com outra amostra: nos emergentes, pesam mais os componentes de expectativa dos EUA. O canal depende do país e do período.
- Países com mais vulnerabilidade macrofinanceira (déficit externo, muito estrangeiro na curva local) sofrem mais.
- As estimativas de prêmio de prazo dependem do modelo e são revisadas.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Steepener (aposta na inclinação da curva)](../../trades/steepener.md), [Hedge com Treasuries pagos](../../trades/hedge-ust.md), [Payer (pagar juros)](../../trades/payer.md)
<!-- /trades:auto -->

[^albagli2018]: Albagli, Ceballos, Claro & Romero (2018), *BIS Working Papers* 719.
[^caballero2023]: Caballero & Upper (2023), *BIS Working Papers* 1081.
[^willer2020]: Willer, Chandran & Lam (2020), seção 6.17.
