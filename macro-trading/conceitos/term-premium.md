---
type: Concept
title: "Prêmio de prazo (term premium)"
description: "O yield extra pago acima da trajetória esperada dos juros curtos; é estimado por modelos sem arbitragem como o ACM."
tags: [term-premium, valuation, acm]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Prêmio de prazo (term premium)

**Definição:** o retorno extra por ficar com um título longo em vez de rolar o curto, descontada a trajetória esperada da taxa básica.

**Como estimar:** (1) o realizado contra o esperado, que exige uma história longa (difícil em EM); (2) pesquisas, que não cobrem prazos longos; (3) **modelos dinâmicos sem arbitragem** (Adrian, Crump e Moench, 2013).

**No livro:** receber o swap de 5 anos quando o prêmio está **mais de 1 desvio-padrão acima** da própria história funciona (Sharpe de 1,18). Não serve para ranquear países.

**Para quantificar:** veja [Como medir o prêmio de prazo](medir-term-premium.md) (os métodos, os dados e por que os números divergem), [Previsibilidade do excesso de retorno](previsibilidade-excesso-retorno.md) e [Prêmio de risco de inflação](premio-risco-inflacao.md).

**Outras fontes:**
- **Modelo ACM:** usa cinco componentes principais e três passos de OLS. O Fed de Nova York publica a estimativa diária para prazos de 1 a 10 anos desde 1961 ([fonte](../fontes/adrian-crump-moench-2013-acm.md)).
- **O prêmio varia e é previsível:** Campbell e Shiller (1991) e Cochrane e Piazzesi (2005) rejeitam a ideia de prêmio constante. Veja [hipótese das expectativas](hipotese-das-expectativas.md).
- **Distorce o sinal de recessão:** um prêmio baixo pode inverter o 2s10s sem que o mercado espere cortes. Veja [curva e recessão](curva-e-recessao.md).
- **Em EM:** o prêmio de prazo dos EUA é um canal importante de contágio para a ponta longa local (BIS). Veja [Alta do prêmio de prazo dos EUA inclina as curvas EM](../regras/curva/term-premium-eua-inclina-curvas-em.md).
