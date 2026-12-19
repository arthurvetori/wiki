---
type: Trading Rule
title: "Pese trades de curva por beta, não só por DV01"
description: "Um steepener neutro em DV01 ainda carrega beta ao nível dos juros, porque inclinação e nível andam juntos. Meça esse beta e ajuste os pesos (por regressão ou PCA) para apostar só na curva."
tags: [curva, dv01, beta, pca, hedge, steepener, flattener, butterfly]
x-wiki-asset-class: [em-rates]
x-wiki-trade-types: [steepener, flattener, butterfly]
sources:
  - id: litterman1991
    resource: ../../fontes/litterman-scheinkman-1991-fatores-comuns.md
    title: "Litterman & Scheinkman (1991)"
  - id: cme-curve
    resource: ../../fontes/cme-yield-curve-spread-trades.md
    title: "CME Group, Yield Curve Spread Trades"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Pese trades de curva por beta, não só por DV01

> **Regra:** monte [steepeners](../../trades/steepener.md) e [flatteners](../../trades/flattener.md) neutros em [DV01](../../conceitos/dv01.md), como ponto de partida. Depois **meça** quanto o spread anda com o nível (beta do spread ao yield de 10 anos, por exemplo). Se o beta for relevante, ajuste os pesos por regressão ou PCA. Para [butterflies](../../trades/butterfly.md), neutralize nível **e** inclinação.

## Por que funciona
- Nível, inclinação e curvatura explicam quase toda a variação da curva, mas só o nível é neutralizado pelo DV01.[^litterman1991]
- Em muitos mercados, **a curva achata quando os juros sobem** (bear flattening) e inclina quando caem (bull steepening). Um steepener neutro em DV01 então vira, na prática, um **receiver disfarçado**. Isso é bom se for intencional, mas não se você achava que apostava só na inclinação.

## Como fazer
1. **DV01-neutro:** quantidade da perna longa = DV01 da curta ÷ DV01 da longa. Com futuros, use as razões de contrato (a CME lista spreads com razões já prontas).[^cme-curve]
2. **Beta-ajustado:** regrida a variação do yield curto na variação do longo (ou o contrário) e use o coeficiente para pesar as pernas.
3. **PCA:** escolha pesos que zerem a exposição ao 1º componente (nível) no steepener e aos 1º e 2º componentes na butterfly.
4. Reestime periodicamente. Betas e componentes mudam com o regime e com o ciclo do BC.

## Evidência
- Litterman e Scheinkman (1991): um hedge só por duration deixa exposições relevantes de inclinação e curvatura.
- CME: a execução padrão de spreads de curva com futuros já usa razões neutras em DV01, não 1:1 em número de contratos.

## Ressalvas
- Pesos por regressão são **históricos**. Numa mudança de regime (por exemplo, o BC perde credibilidade e vem bear steepening), o beta pode trocar de sinal.
- Pesos diferentes mudam o **carry** do trade. Compare o carry e o roll-down de cada versão antes de escolher.
- Em EM, a liquidez de vértices longos pode tornar inviável ajustar o peso com precisão.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Steepener (aposta na inclinação da curva)](../../trades/steepener.md), [Flattener (aposta no achatamento da curva)](../../trades/flattener.md), [Butterfly (aposta na curvatura da curva)](../../trades/butterfly.md)
<!-- /trades:auto -->

[^litterman1991]: Litterman & Scheinkman (1991), *Journal of Fixed Income*.
[^cme-curve]: CME Group, *Yield Curve Spread Trades* e *Treasury ICS Overview*.
