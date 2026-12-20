---
type: Concept
title: "Fatos estilizados dos retornos: onde a estatística clássica falha"
description: "As propriedades empíricas dos retornos que violam as hipóteses de livro-texto (independência, normalidade, variância constante) e o que fazer com cada uma."
tags: [fatos-estilizados, caudas-grossas, agrupamento-de-volatilidade, autocorrelacao, nao-normalidade]
x-wiki-asset-class: [estatistica]
sources:
  - id: ext
    resource: ../fontes/referencias-estatistica-financeira.md
    title: "Referências de estatística financeira"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Fatos estilizados dos retornos: onde a estatística clássica falha

O livro de Ross supõe quase sempre observações **independentes** e, para os testes paramétricos, **normais**. Retornos de mercado violam as duas coisas de formas conhecidas (Cont, 2001):[^cont]

| Fato | O que se observa | Consequência | Correção |
|---|---|---|---|
| **Caudas grossas** | movimentos de 5 ou mais desvios muito mais frequentes que na normal (Mandelbrot, 1963)[^mandelbrot] | VaR normal subestima perdas extremas; testes t perdem confiabilidade em amostras pequenas | t de Student, VaR histórico, ES, testes não paramétricos, [Chebyshev](estatistica-descritiva.md) como limite |
| **Retornos quase sem autocorrelação** | autocorrelação linear dos retornos perto de zero (exceto em horizontes muito curtos) | prever a direção é difícil | testes de aleatoriedade antes de acreditar num padrão |
| **Agrupamento de volatilidade** | \|r\| e r² têm autocorrelação positiva e persistente | dados não são IID; erros-padrão ingênuos erram | GARCH/EWMA para σ; Newey-West; bootstrap em blocos |
| **Assimetria ganho/perda** | quedas maiores que altas em índices de ações | média e mediana diferem | relatar assimetria; usar ES |
| **Efeito alavancagem** | volatilidade sobe quando o preço cai | correlação negativa entre retorno e volatilidade futura | modelos com assimetria (GJR, Heston com ρ < 0) |
| **Normalidade agregacional** | em horizontes longos a distribuição se aproxima da normal | o TCL ajuda para mensais, não para diários | escolher a frequência conforme o uso |
| **Não estacionariedade** | regimes, quebras estruturais | parâmetros estimados no passado podem não valer | janelas móveis, [CUSUM](controle-estatistico-de-processos.md) |

Veja também [volatilidade histórica e GARCH](../../opcoes/conceitos/volatilidade-historica.md).

[^cont]: Cont (2001), *Quantitative Finance* 1(2).
[^mandelbrot]: Mandelbrot (1963), *Journal of Business* 36(4).
