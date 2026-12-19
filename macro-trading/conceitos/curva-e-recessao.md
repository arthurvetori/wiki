---
type: Concept
title: "Curva invertida e recessão"
description: "Spread 10 anos menos 3 meses negativo antecipa recessão nos EUA de 2 a 6 trimestres à frente. O spread forward de curto prazo é um sinal mais limpo que o 2s10s."
tags: [curva, recessao, inversao, 10y3m, near-term-forward-spread]
sources:
  - id: estrella1996
    resource: ../fontes/estrella-mishkin-1996-curva-recessao.md
  - id: engstrom2019
    resource: ../fontes/engstrom-sharpe-2019-near-term-forward-spread.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Curva invertida e recessão

**Definição:** a curva está **invertida** quando o juro longo fica abaixo do curto. Nos EUA, a inversão do spread **10 anos menos 3 meses** é um dos melhores preditores de recessão conhecidos.

**Evidência:**
- **Estrella e Mishkin (1996):** um probit com o spread 10y-3m estima a probabilidade de recessão 4 trimestres à frente. Ele vence outros indicadores financeiros e macro no horizonte de 2 a 6 trimestres.[^estrella1996]
- **Engstrom e Sharpe (2019):** o **spread forward de curto prazo** (a forward de 3 meses daqui a 6 trimestres menos a T-bill de hoje) domina o 2s10s. Ele mede quase só a expectativa de cortes do Fed, sem a distorção do prêmio de prazo.[^engstrom2019]

**Leituras úteis:**
- A curva não *causa* recessão. Ela mostra que o mercado espera **cortes**, em geral porque prevê desaceleração.
- O 2s10s pode inverter só porque o [prêmio de prazo](term-premium.md) está baixo (por exemplo, com compras de títulos pelo BC). Prefira o 10y-3m ou o spread forward curto.
- O sinal tem defasagem longa e variável. Não diz **quando** a recessão começa.

**Para trading:** veja [Inversão da curva antecipa cortes: prepare o steepener](../regras/curva/inversao-antecipa-cortes.md) e [Recessão nos EUA: receba juros EM](../regras/macro-global/recessao-eua-receber-em.md).

[^estrella1996]: Estrella & Mishkin (1996), *FRBNY Current Issues* 2(7).
[^engstrom2019]: Engstrom & Sharpe (2019), *Financial Analysts Journal* 75(4).
