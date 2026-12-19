---
type: Source
title: "Term Structure Estimation with Survey Data on Interest Rate Forecasts (Kim & Orphanides, 2012)"
description: "Mostra que incluir pesquisas de previsão do juro curto na estimação de modelos de curva reduz o problema de amostra pequena e dá prêmios de prazo mais plausíveis."
resource: https://www.federalreserve.gov/econres/feds/term-structure-estimation-with-survey-data-on-interest-rate-forecasts.htm
tags: [artigo, term-premium, pesquisas, modelo-afim, vies-amostra-pequena]
author: [Don H. Kim, Athanasios Orphanides]
publisher: Journal of Financial and Quantitative Analysis
year: 2012
x-wiki-citation: "Kim, D. H. & Orphanides, A. (2012). Term Structure Estimation with Survey Data on Interest Rate Forecasts. Journal of Financial and Quantitative Analysis, 47(1), 241-272."
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Kim & Orphanides (2012): curva com dados de pesquisa

**Problema:** com poucas décadas de dados e juros muito persistentes, um modelo de curva estimado só com yields mede mal a **velocidade de reversão** dos juros. Assim, separa mal expectativa e prêmio.

**Solução:** acrescentar as **previsões de pesquisa** para o juro curto (de profissionais de mercado) como dado adicional na estimação de um modelo afim gaussiano de três fatores. As pesquisas "ancoram" as expectativas e reduzem o problema de amostra pequena.

**Por que importa para EM:** as amostras de mercados emergentes são ainda mais curtas. Usar pesquisas (no Brasil, o Focus) é uma forma prática de estimar o prêmio com menos viés.

**Onde aparece na wiki:**
- [Como medir o prêmio de prazo](../conceitos/medir-term-premium.md)
- Base do modelo [Kim-Wright](kim-wright-2005-modelo-tres-fatores.md)
