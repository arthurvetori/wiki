# Directory Update Log

## 2026-12-20

**Seção nova: estatistica/** Criada a partir de *Introduction to Probability and Statistics for Engineers and Scientists*, 4ª ed. (Ross, 2009), com aplicações a trading. Conteúdo:
- 18 conceitos, um por capítulo do livro (descritiva, Bayes, esperança e variância, distribuições, TCL, estimação, intervalos, testes, regressão, ANOVA, aderência, não paramétricos, controle de qualidade, taxa de falha, simulação e bootstrap), mais os fatos estilizados dos retornos.
- 8 aplicações (pasta `trades/`): testar e comparar estratégias, hedge por regressão, estimar risco, monitorar em produção, testar aleatoriedade, Monte Carlo, classificar sinais.
- 16 regras, em `inferencia/`, `modelagem/` e `monitoramento-e-simulacao/`.
- Fonte extra com artigos de estatística financeira (Mandelbrot, Cont, Granger-Newbold, Newey-West, Lo-MacKinlay, Efron, Politis-Romano, Page, White).
- Implementações em `estatistica/codigo/estatistica.py`, com 22 testes; 14 deles reproduzem 18 exemplos do livro.

## 2026-12-20

**Seção nova: trading-quantitativo/** Pesquisa de estratégias quantitativas comuns em artigos acadêmicos (versões publicadas conferidas). Conteúdo:
- 3 fontes: fatores e anomalias; arbitragem estatística, market making e volatilidade; metodologia de backtest, custos e dimensionamento.
- 15 tipos de trade: momentum cross-section, trend following, valor, carry multiativos, baixo risco (BAB), qualidade, multifator, pares, stat arb por resíduos, reversão de curto prazo, PEAD, venda de volatilidade, market making, risk parity e vol targeting.
- 10 conceitos: métricas, vieses de backtest, overfitting e múltiplos testes, validação com purga, modelos de fator, lei fundamental, custos e impacto, cointegração e OU, dimensionamento, decaimento e crowding.
- 18 regras, em `pesquisa-e-backtest/`, `fatores/`, `arbitragem-estatistica/` e `execucao-e-risco/`.
- Implementações em `trading-quantitativo/codigo/quant.py`, com 14 testes.

## 2026-12-19

**Seção nova: derivativos/** Criada a partir de *Options, Futures, and Other Derivatives*, 11ª ed. global (Hull, 2022). Conteúdo:
- 12 conceitos: forwards e futuros, hedge, OIS/SOFR, swaps, propriedades das opções, avaliação neutra ao risco, processos e Itô, VaR/ES, risco de crédito, ajustes de convexidade, securitização, commodities e opções reais.
- Pasta **xva/** com 7 páginas: visão geral, exposição e netting, CVA, DVA, FVA, MVA e KVA, com o debate teoria contra prática do cap. 9 e o contexto regulatório (SA-CCR, BA/SA-CVA, margem inicial bilateral e SIMM).
- 3 páginas de modelos, 8 tipos de trade e 14 regras, em `xva/`, `hedge/`, `risco-de-mercado/` e `licoes/`.
- Implementações em `derivativos/codigo/derivativos.py`, com 11 testes que reproduzem os exemplos do livro (CVA de 5,77 no forward de ouro, os quatro casos de colateral, o netting de 40 para 15).
- Fonte extra com as referências de XVA e os documentos do BCBS.

**Validação:** todas as seções passam no `gerar_indices.py --check`. Os testes passam: opcoes 19, renda-fixa 17, derivativos 11. Ainda não houve revisão humana.

## 2026-12-19

**Seção nova: renda-fixa/** Criada a partir de *Fixed-Income Securities* (Martellini, Priaulet e Priaulet, 2003). Conteúdo:
- 11 conceitos: preços e taxas, estrutura a termo, curva zero, duration e convexidade, hedge por fatores, swaps, futuros e CTD, opções embutidas e OAS, spread de crédito, MBS e ABS, gestão passiva.
- 5 modelos: comparativo de modelos de juros, árvore binomial calibrada, Vasicek e CIR, Black-76 para caps e swaptions, modelos de crédito.
- 11 tipos de trade e 13 regras, em `gestao-ativa/`, `risco/`, `derivativos-de-juros/` e `credito/`.
- Implementações em `renda-fixa/codigo/renda_fixa.py`, com 17 testes passando.

**Validação** O `scripts/gerar_indices.py` agora confere campos obrigatórios, os `resource` das fontes, notas de rodapé sem definição e títulos duplicados, além dos links. Também passou a gravar com fim de linha LF. Todas as seções passam na validação. Ainda não houve revisão humana.

## 2026-12-19

**Seção nova: opcoes/** Criada a partir de *Option Volatility and Pricing* (Natenberg, 2015), *FX Options and Structured Products* (Wystup, 2006) e *Foreign Exchange Option Pricing* (Clark, 2011), mais uma página com os artigos clássicos dos modelos. Conteúdo:
- 10 conceitos: volatilidade, vol histórica, vol implícita, estrutura a termo, smile e skew, convenções de FX, gregas, hedge dinâmico, paridade put-call e exercício antecipado.
- 9 modelos com trade-offs: comparativo, Black-Scholes/GK/Black-76, binomial, vanna-volga, vol local, Heston, SABR, LSV e métodos numéricos.
- 12 tipos de trade e 16 regras, em `volatilidade/`, `estrategias/`, `skew/`, `risco-de-modelo/` e `fx/`.
- Implementações em `opcoes/codigo/opcoes.py`, com 19 testes passando.

O `AGENTS.md` foi atualizado. Ainda não houve revisão humana.

## 2026-12-19

**Fontes externas: quantificação do prêmio de prazo** Foram criadas 12 páginas de fonte: Kim-Wright, Kim-Orphanides, BIS (Cohen, Hördahl e Xia), Bauer-Rudebusch-Wu, Crump-Eusepi-Moench, Cieslak-Povala, Ludvigson-Ng, Bauer-Hamilton, Wright, Abrahams et al., BCB (curva DI) e Chernov-Creal-Hördahl. Também foram criados 3 conceitos (como medir o prêmio de prazo, previsibilidade do excesso de retorno e prêmio de risco de inflação) e 4 regras em `regras/curva/`. O `term-premium` passou a apontar para esses conceitos. As fontes foram lidas por resumos e páginas oficiais. Ainda não houve revisão humana.

## 2026-12-19

**Fontes externas: curva de juros** Complemento ao livro de Willer com artigos acadêmicos, pesquisa de bancos centrais (Fed, Fed de NY, BIS) e material da CME. Foram criadas 11 páginas de fonte, a classe de regras `regras/curva/` (5 regras), o trade `butterfly` e 4 conceitos (nível, inclinação e curvatura; hipótese das expectativas; regimes da curva; curva e recessão). Também ganharam a seção "Outras fontes" as páginas `steepener`, `flattener`, `carry` e `term-premium`. Conteúdo gerado por `claude-code/claude-opus-5-5` a partir de resumos e páginas oficiais dos artigos, sem leitura integral de todos os PDFs. Ainda não foi revisado por humano.

## 2026-12-13

**Reorganização** `conceitos/`, `fontes/`, `regras/` e `trades/` foram movidos para a seção `macro-trading/`, abrindo espaço para outras seções. Os slugs de trade agora valem dentro de cada seção (`scripts/gerar_indices.py`).

## 2026-12-13

**Creation** Bundle criado. Ingestão completa de *Trading Fixed Income and FX in Emerging Markets* (Willer, Chandran & Lam, 2020): regras dos capítulos 1 a 11, organizadas por classe de ativo, mais as páginas de tipos de trade e de conceitos. Conteúdo gerado por `claude-code/claude-opus-5-5`, ainda não revisado por humano.
