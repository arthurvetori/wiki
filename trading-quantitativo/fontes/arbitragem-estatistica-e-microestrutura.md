---
type: Source
title: "Referências: arbitragem estatística, market making e volatilidade"
description: "Artigos sobre pares, arbitragem estatística por fatores, o episódio dos quants em agosto de 2007, market making em livro de ofertas e o prêmio de risco de variância."
tags: [arbitragem-estatistica, pares, cointegracao, market-making, microestrutura, volatilidade]
x-wiki-asset-class: [quant-acoes, quant-microestrutura]
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Referências: arbitragem estatística, market making e volatilidade

## Pares e arbitragem estatística
| Referência | O que mostra | Página |
|---|---|---|
| Gatev, E., Goetzmann, W. e Rouwenhorst, K. G. (2006). "Pairs Trading: Performance of a Relative-Value Arbitrage Rule". *Review of Financial Studies* 19(3), 797–827. | Pares escolhidos pela menor distância entre preços normalizados renderam até cerca de 11% ao ano de excesso (carteiras autofinanciadas, EUA 1962–2002) | [pares](../trades/pares.md) |
| Do, B. e Faff, R. (2010). "Does Simple Pairs Trading Still Work?". *Financial Analysts Journal* 66(4), 83–95. | O retorno da mesma regra caiu para cerca de 0,24% ao mês em 2003–2009, principalmente por mais risco de arbitragem (pares que divergem e não voltam), mas foi bom na crise de 2007–09 | [regra](../regras/arbitragem-estatistica/pares-exigem-cointegracao-e-stop.md) |
| Engle, R. e Granger, C. (1987). "Co-Integration and Error Correction". *Econometrica* 55(2), 251–276. | Base da cointegração: duas séries não estacionárias com uma combinação linear estacionária | [cointegração e OU](../conceitos/cointegracao-e-ornstein-uhlenbeck.md) |
| Avellaneda, M. e Lee, J.-H. (2010). "Statistical Arbitrage in the U.S. Equities Market". *Quantitative Finance* 10(7), 761–782. | Modela o resíduo de cada ação contra fatores de PCA ou ETFs setoriais como Ornstein-Uhlenbeck e opera o "s-score"; Sharpe de 1,1 com ETFs em 1997–2007, com piora depois de 2002, e 0,9 com PCA em 2003–2007 | [stat arb por resíduos](../trades/stat-arb-residual.md) |
| Khandani, A. e Lo, A. (2011). "What Happened to the Quants in August 2007? Evidence from Factors and Transactions Data". *Journal of Financial Markets* 14(1), 1–46. | A liquidação rápida de grandes carteiras quant market-neutral derrubou estratégias parecidas na semana de 6 de agosto de 2007; uma estratégia de reversão simulada perdeu naquela semana e lucrou antes e depois | [regra](../regras/arbitragem-estatistica/estrategias-parecidas-quebram-juntas.md) |

## Market making e execução
| Referência | O que mostra | Página |
|---|---|---|
| Avellaneda, M. e Stoikov, S. (2008). "High-Frequency Trading in a Limit Order Book". *Quantitative Finance* 8(3), 217–224. | Market maker com aversão a risco cota em torno de um preço de reserva que se afasta do mid conforme o estoque; o spread depende da volatilidade, do horizonte e da intensidade das ordens | [market making](../trades/market-making.md) |
| Glosten, L. e Milgrom, P. (1985). "Bid, Ask and Transaction Prices in a Specialist Market with Heterogeneously Informed Traders". *Journal of Financial Economics* 14(1), 71–100. | Parte do spread paga o risco de negociar com quem sabe mais (seleção adversa) | [market making](../trades/market-making.md) |
| Almgren, R. e Chriss, N. (2000). "Optimal Execution of Portfolio Transactions". *Journal of Risk* 3(2), 5–39. | Executar uma ordem grande troca custo de impacto (pressa) por risco de preço (demora); a trajetória ótima é uma curva de seno hiperbólico | [custos e impacto](../conceitos/custos-de-transacao-e-impacto.md) |

## Volatilidade
| Referência | O que mostra | Página |
|---|---|---|
| Carr, P. e Wu, L. (2009). "Variance Risk Premiums". *Review of Financial Studies* 22(3), 1311–1341. | Mede o prêmio de variância como a diferença entre a variância realizada e o preço de um variance swap sintético; em índices o prêmio é grande, negativo para o comprador de variância e variável no tempo | [venda de volatilidade](../trades/venda-de-volatilidade.md) |
| Bakshi, G. e Kapadia, N. (2003). "Delta-Hedged Gains and the Negative Market Volatility Risk Premium". *Review of Financial Studies* 16(2), 527–566. | Opções de índice compradas e hedgeadas no delta perdem em média: o mercado cobra para segurar volatilidade | [venda de volatilidade](../trades/venda-de-volatilidade.md) |
