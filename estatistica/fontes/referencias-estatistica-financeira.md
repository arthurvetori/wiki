---
type: Source
title: "Referências: estatística aplicada a séries financeiras"
description: "Artigos que adaptam a estatística clássica a retornos de mercado: caudas grossas, autocorrelação, regressão espúria, erro-padrão robusto, bootstrap para séries dependentes, CUSUM e o teste de realidade para mineração de dados."
tags: [estatistica, series-temporais, caudas-grossas, bootstrap, newey-west]
x-wiki-asset-class: [estatistica]
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Referências: estatística aplicada a séries financeiras

| Referência | O que traz | Página |
|---|---|---|
| Mandelbrot, B. (1963). "The Variation of Certain Speculative Prices". *Journal of Business* 36(4), 394–419. | Variações de preço têm caudas muito mais grossas que a normal | [fatos estilizados](../conceitos/fatos-estilizados-dos-retornos.md) |
| Cont, R. (2001). "Empirical Properties of Asset Returns: Stylized Facts and Statistical Issues". *Quantitative Finance* 1(2), 223–236. | Lista dos fatos estilizados: caudas grossas, ausência de autocorrelação nos retornos, agrupamento de volatilidade, assimetria ganho/perda, efeito alavancagem | [fatos estilizados](../conceitos/fatos-estilizados-dos-retornos.md) |
| Granger, C. e Newbold, P. (1974). "Spurious Regressions in Econometrics". *Journal of Econometrics* 2(2), 111–120. | Regredir uma série não estacionária em outra produz t e R² altos sem relação nenhuma | [regra](../regras/modelagem/nao-regrida-precos-em-precos.md) |
| Newey, W. e West, K. (1987). "A Simple, Positive Semi-Definite, Heteroskedasticity and Autocorrelation Consistent Covariance Matrix". *Econometrica* 55(3), 703–708. | Erro-padrão robusto a heterocedasticidade e autocorrelação | [regra](../regras/inferencia/corrija-o-erro-padrao-para-dependencia.md) |
| Lo, A. e MacKinlay, C. (1988). "Stock Market Prices Do Not Follow Random Walks: Evidence from a Simple Specification Test". *Review of Financial Studies* 1(1), 41–66. | Teste de razão de variâncias para passeio aleatório | [teste de aleatoriedade](../trades/teste-de-aleatoriedade.md) |
| Efron, B. (1979). "Bootstrap Methods: Another Look at the Jackknife". *Annals of Statistics* 7(1), 1–26. | O bootstrap original | [simulação](../conceitos/simulacao-bootstrap-e-permutacao.md) |
| Politis, D. e Romano, J. (1994). "The Stationary Bootstrap". *Journal of the American Statistical Association* 89(428), 1303–1313. | Bootstrap em blocos de tamanho aleatório para séries dependentes | [regra](../regras/monitoramento-e-simulacao/bootstrap-preserve-a-dependencia.md) |
| Page, E. S. (1954). "Continuous Inspection Schemes". *Biometrika* 41(1/2), 100–115. | Origem do CUSUM | [controle](../conceitos/controle-estatistico-de-processos.md) |
| White, H. (2000). "A Reality Check for Data Snooping". *Econometrica* 68(5), 1097–1126. | Teste por bootstrap para o melhor de muitos modelos, corrigindo a mineração de dados | [regra](../regras/inferencia/p-valor-nao-e-probabilidade-da-hipotese.md) |

Veja também a metodologia de backtest da seção [trading quantitativo](../../trading-quantitativo/fontes/metodologia-de-backtest-e-execucao.md).
