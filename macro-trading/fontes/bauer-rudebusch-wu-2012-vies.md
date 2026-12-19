---
type: Source
title: "Correcting Estimation Bias in Dynamic Term Structure Models (Bauer, Rudebusch & Wu, 2012)"
description: "Mostra que os modelos de curva padrão têm viés de amostra pequena: superestimam a velocidade de reversão dos juros e geram prêmios de prazo enganosos."
resource: https://www.frbsf.org/research-and-insights/publications/working-papers/2012/04/correcting-estimation-bias-in-dynamic-term-structure-models/
tags: [artigo, term-premium, vies-amostra-pequena, modelo-afim, econometria]
author: [Michael D. Bauer, Glenn D. Rudebusch, Jing Cynthia Wu]
publisher: Journal of Business & Economic Statistics
year: 2012
x-wiki-citation: "Bauer, M. D., Rudebusch, G. D. & Wu, J. C. (2012). Correcting Estimation Bias in Dynamic Term Structure Models. Journal of Business & Economic Statistics, 30(3), 454-467."
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Bauer, Rudebusch & Wu (2012): o viés dos modelos de curva

**Ideia central:** as estimativas convencionais de modelos dinâmicos de curva têm um **viés forte de amostra pequena**. Elas fazem os juros parecerem menos persistentes do que são, então os juros curtos esperados voltam rápido demais para a média. O resultado são **expectativas estáveis demais** e um **prêmio de prazo que absorve quase toda a variação** dos yields longos.

**Quando o viés é pior:** amostra curta e juros muito persistentes, exatamente o caso dos mercados emergentes.

**Correção:** simulação repetida (bootstrap ou inferência indireta) para corrigir os coeficientes. Com a correção, as expectativas de juros oscilam mais e o prêmio de prazo fica menos volátil, o que é mais plausível do ponto de vista macro.

**Debate relacionado:** num comentário na AER (2014), os autores mostram que a relação entre prêmio de prazo e incerteza de inflação de [Wright (2011)](wright-2011-incerteza-inflacao.md) sobrevive à correção. Mudam, porém, as conclusões sobre a tendência e o ciclo do prêmio.

**No Brasil:** Moraes e Caldeira (*Revista Brasileira de Finanças*) aplicam a correção à curva brasileira e acham que ela aumenta a volatilidade estimada da taxa neutra ao risco.

**Onde aparece na wiki:**
- [Como medir o prêmio de prazo](../conceitos/medir-term-premium.md)
- [Confie na direção do prêmio de prazo, não no nível](../regras/curva/compare-modelos-de-term-premium.md)
