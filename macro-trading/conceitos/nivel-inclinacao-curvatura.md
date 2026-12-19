---
type: Concept
title: "Nível, inclinação e curvatura (fatores da curva)"
description: "Os três componentes principais que explicam quase toda a variação da curva de juros. Steepeners e flatteners operam a inclinação, e butterflies, a curvatura."
tags: [curva, pca, nivel, inclinacao, curvatura, hedge]
sources:
  - id: litterman1991
    resource: ../fontes/litterman-scheinkman-1991-fatores-comuns.md
  - id: brooks2017
    resource: ../fontes/brooks-moskowitz-2017-yield-curve-premia.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Nível, inclinação e curvatura

**Definição:** ao rodar uma análise de componentes principais (PCA) sobre as **variações diárias ou semanais** dos yields de vários prazos, surgem três fatores dominantes:[^litterman1991]

| Fator | Forma | Quanto explica (EUA) | Trade que isola o fator |
|---|---|---|---|
| **Nível** | todos os prazos andam juntos | ~90% | [receiver](../trades/receiver.md) / [payer](../trades/payer.md), [duration](../trades/duration-overweight.md) |
| **Inclinação** | curto e longo andam em sentidos opostos | a maior parte do resto | [steepener](../trades/steepener.md) / [flattener](../trades/flattener.md) |
| **Curvatura** | o miolo anda contra as duas pontas | pouco, mas negociável | [butterfly](../trades/butterfly.md) |

**Por que importa:**
- Um hedge só por [DV01](dv01.md) neutraliza o nível, mas deixa a posição exposta à inclinação e à curvatura.
- Na prática, os fatores **não são independentes**: em muitos mercados, quando o nível sobe a curva tende a achatar (ou a inclinar, conforme o regime). Por isso um steepener neutro em DV01 ainda costuma ter **beta ao nível**. Veja [Pese trades de curva por beta, não só por DV01](../regras/curva/pese-curva-por-beta.md).
- Os pesos de um PCA mudam com a amostra. Reestime de tempos em tempos.

**Prêmios por fator:** Brooks e Moskowitz (2017) mostram que valor, momentum e [carry](carry.md) explicam os retornos esperados ligados a esses fatores melhor que os próprios componentes.[^brooks2017]

[^litterman1991]: Litterman & Scheinkman (1991), *Journal of Fixed Income*.
[^brooks2017]: Brooks & Moskowitz (2017), *Yield Curve Premia*, working paper.
