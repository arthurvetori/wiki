---
type: Concept
title: "Taxas de juros, OIS e a transição da Libor para SOFR"
description: "Taxas zero, forward e par, bootstrap da curva e a mudança das taxas de referência: as taxas overnight (SOFR, SONIA, €STR) substituíram a Libor e passaram a ser a base do desconto livre de risco."
tags: [taxas, ois, sofr, libor, bootstrap, desconto, fra]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Taxas de juros, OIS e a transição da Libor para SOFR

## Conceitos (cap. 4)
- **Capitalização:** a frequência é a "unidade" da taxa. Em derivativos, usa-se muito a capitalização **contínua**.
- **Taxa zero, par yield e forward**, e o **bootstrap** da curva a partir de instrumentos de prazos crescentes. Veja [preços e taxas](../../renda-fixa/conceitos/precos-e-taxas.md) e [curva zero](../../renda-fixa/conceitos/curva-zero.md).
- **FRA:** troca uma taxa flutuante por uma fixa sobre um principal e um período futuros.
- **Duration:** sensibilidade a deslocamentos pequenos e paralelos da curva zero. Veja [duration](../../renda-fixa/conceitos/duration-e-convexidade.md).
- **Teoria da preferência por liquidez:** as forwards ficam acima das taxas esperadas porque quem toma prefere prazos longos e quem empresta, curtos.

## A virada da 11ª edição: taxas overnight
A Libor, baseada em estimativas de bancos e com risco de crédito bancário, foi descontinuada. As taxas de referência passaram a ser **overnight** (SOFR nos EUA, SONIA no Reino Unido, €STR no euro).[^hull2022]
- **OIS (overnight indexed swap):** troca uma taxa fixa pela média composta da taxa overnight. A curva OIS é a melhor aproximação da taxa **livre de risco** e é usada para **descontar** derivativos colateralizados.
- **Futuros de SOFR de 3 meses** substituem os de Eurodólar: são futuros sobre a SOFR composta num período.
- **Spread Libor-OIS:** foi um termômetro de estresse bancário (explodiu em 2008).

## Por que importa para XVA
Derivativos **colateralizados** são descontados pela taxa paga sobre o colateral (≈ OIS). Derivativos **não colateralizados** levantam a questão do custo de financiamento, ou seja, o [FVA](../xva/fva.md).

[^hull2022]: Hull (2022), caps. 4, 6 e 7.
