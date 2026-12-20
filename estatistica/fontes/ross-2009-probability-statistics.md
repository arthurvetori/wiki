---
type: Source
title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists, 4ª ed."
description: "Livro-texto de probabilidade e estatística aplicada: descritiva, probabilidade, distribuições, amostragem, estimação, testes, regressão, ANOVA, aderência, não paramétricos, controle de qualidade, confiabilidade e simulação."
tags: [estatistica, probabilidade, inferencia, regressao, livro]
x-wiki-asset-class: [estatistica]
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists, 4ª ed.

**Referência:** Sheldon M. Ross, *Introduction to Probability and Statistics for Engineers and Scientists*, 4ª ed. Academic Press (Elsevier), 2009. ISBN 978-0-12-370483-2.

## Como o livro é usado nesta seção
O livro não é de finanças (os exemplos são de engenharia, medicina e controle de qualidade, com um ou outro sobre ações). Esta seção traduz as ferramentas para trading: cada [conceito](../conceitos/) resume um capítulo, as páginas de [aplicações](../trades/) mostram onde a ferramenta entra no trabalho de um trader ou quant, e as [regras](../regras/) apontam os erros mais comuns. Onde o livro supõe dados independentes e normais e os retornos não são, as páginas dizem isso e apontam correções da [literatura de séries financeiras](referencias-estatistica-financeira.md).

## Mapa dos capítulos
| Cap. | Tema | Página |
|---|---|---|
| 1–2 | Estatística descritiva, desigualdade de Chebyshev, correlação amostral | [descritiva](../conceitos/estatistica-descritiva.md) |
| 3 | Probabilidade, condicional, Bayes, independência | [Bayes](../conceitos/probabilidade-condicional-e-bayes.md) |
| 4 | Variáveis aleatórias, esperança, variância, covariância, função geradora de momentos, Chebyshev, lei dos grandes números | [esperança e variância](../conceitos/variaveis-aleatorias-esperanca-e-variancia.md) |
| 5 | Binomial, Poisson, hipergeométrica, uniforme, normal, exponencial, gama, qui-quadrado, t, F, logística | [discretas](../conceitos/distribuicoes-discretas.md), [contínuas](../conceitos/distribuicoes-continuas.md), [qui², t e F](../conceitos/qui-quadrado-t-e-f.md) |
| 6 | Média e variância amostrais, teorema central do limite, amostragem de população finita | [TCL](../conceitos/teorema-central-do-limite-e-amostragem.md) |
| 7 | Máxima verossimilhança, intervalos de confiança, viés e erro quadrático médio, estimador bayesiano | [estimação](../conceitos/estimacao-pontual-e-maxima-verossimilhanca.md), [intervalos](../conceitos/intervalos-de-confianca.md) |
| 8 | Testes de hipótese: níveis de significância, p-valor, poder, testes z, t, F, qui², Bernoulli e Poisson | [testes](../conceitos/testes-de-hipotese.md) |
| 9 | Regressão simples e múltipla, inferência, R², resíduos, transformações, mínimos quadrados ponderados, polinomial, logística | [regressão](../conceitos/regressao-linear.md) |
| 10 | Análise de variância com um e dois fatores | [ANOVA](../conceitos/analise-de-variancia.md) |
| 11 | Aderência (qui², Kolmogorov-Smirnov), tabelas de contingência | [aderência](../conceitos/testes-de-aderencia-e-independencia.md) |
| 12 | Testes do sinal, postos com sinal, soma de postos, sequências (runs) | [não paramétricos](../conceitos/testes-nao-parametricos.md) |
| 13 | Cartas de controle: X̄, S, fração defeituosa, média móvel, EWMA, CUSUM | [controle](../conceitos/controle-estatistico-de-processos.md) |
| 14 | Taxa de falha, testes de vida com exponencial e Weibull | [taxa de falha](../conceitos/taxa-de-falha-e-tempo-de-vida.md) |
| 15 | Números aleatórios, bootstrap, testes de permutação, geração de variáveis, número de simulações | [simulação e bootstrap](../conceitos/simulacao-bootstrap-e-permutacao.md) |

## Código
[`estatistica.py`](../codigo/estatistica.py) implementa as ferramentas; [`test_estatistica.py`](../codigo/test_estatistica.py) reproduz 18 exemplos numéricos do livro (Bayes 3.7d, binomial 5.1e–f, TCL 6.3a, intervalos 7.3a–e, teste z 8.3a–b, regressão 9.2a, qui² 11.2a, runs 12.5a, EWMA 13.6c, bootstrap 15.3d, entre outros).
