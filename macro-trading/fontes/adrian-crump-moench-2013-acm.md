---
type: Source
title: "Pricing the Term Structure with Linear Regressions (Adrian, Crump & Moench, 2013)"
description: "O modelo ACM do Fed de Nova York: estima o prêmio de prazo dos Treasuries com regressões lineares sobre componentes principais dos yields."
resource: https://doi.org/10.1016/j.jfineco.2013.04.009
tags: [artigo, term-premium, acm, modelo-afim, fed]
author: [Tobias Adrian, Richard K. Crump, Emanuel Moench]
publisher: Journal of Financial Economics
year: 2013
x-wiki-citation: "Adrian, T., Crump, R. K. & Moench, E. (2013). Pricing the Term Structure with Linear Regressions. Journal of Financial Economics, 110(1), 110-138."
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Pricing the Term Structure with Linear Regressions (ACM, 2013)

**Ideia central:** um modelo afim sem arbitragem estimado em **três passos de mínimos quadrados (OLS)**, rápido e estável. A especificação preferida usa **cinco componentes principais** dos yields como fatores.

**Por que é útil:**
- O Fed de Nova York publica as estimativas do prêmio de prazo ACM para prazos de **1 a 10 anos**, em frequência diária e mensal, desde 1961.
- Fora da amostra, o modelo se sai melhor que a especificação de quatro fatores de Cochrane e Piazzesi (2008), com dinâmica parecida dentro da amostra.

**Uso na wiki:** é o modelo que o livro de Willer cita para estimar o [prêmio de prazo](../conceitos/term-premium.md). Também serve para separar quanto de um movimento da curva é expectativa de juros e quanto é prêmio.

**Onde aparece na wiki:**
- [Prêmio de prazo](../conceitos/term-premium.md)
- [Alta do prêmio de prazo dos EUA inclina as curvas EM](../regras/curva/term-premium-eua-inclina-curvas-em.md)
