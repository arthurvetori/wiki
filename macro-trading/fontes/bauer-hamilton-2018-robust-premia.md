---
type: Source
title: "Robust Bond Risk Premia (Bauer & Hamilton, 2018)"
description: "Com testes robustos à persistência dos regressores, só o nível e a inclinação da curva preveem de forma confiável o excesso de retorno dos títulos. Fatores macro e forwards extras perdem força."
resource: https://www.nber.org/papers/w23480
tags: [artigo, term-premium, previsibilidade, econometria, robustez]
author: [Michael D. Bauer, James D. Hamilton]
publisher: Review of Financial Studies (working paper NBER 23480)
year: 2018
x-wiki-citation: "Bauer, M. D. & Hamilton, J. D. (2018). Robust Bond Risk Premia. Review of Financial Studies, 31(2). Working paper: NBER w23480 (2017)."
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Bauer & Hamilton (2018): prêmios robustos

**Ideia central:** os regressores usados para prever o retorno dos títulos (forwards, fatores macro) são **muito persistentes** e correlacionados com a própria curva. Nessas condições, os testes padrão rejeitam a hipótese nula com frequência demais. No caso de Ludvigson e Ng, o tamanho real chega a **54%** quando deveria ser 5%.

**Resultado:** com um bootstrap que respeita essa estrutura, só o **nível** e a **inclinação** da curva continuam sendo preditores robustos do excesso de retorno. Os autores não acham evidência convincente de risco macro fora da curva. No caso de Ludvigson e Ng, o R² sobe de 0,25 para 0,35 com os fatores macro, mas o aumento fica dentro do intervalo de confiança do bootstrap.

**Status:** circulou como NBER w23480 (2017). Não confirmamos aqui todos os detalhes da versão publicada.

**Onde aparece na wiki:**
- [Nível e inclinação são os preditores robustos do prêmio](../regras/curva/preditores-robustos-nivel-inclinacao.md)
- [Previsibilidade do excesso de retorno dos títulos](../conceitos/previsibilidade-excesso-retorno.md)
