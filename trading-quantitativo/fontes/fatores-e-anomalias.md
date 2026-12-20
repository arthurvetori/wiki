---
type: Source
title: "Referências: fatores e anomalias (momentum, valor, carry, baixo risco, qualidade)"
description: "Artigos acadêmicos que documentam os principais prêmios sistemáticos usados em trading quantitativo, com as versões publicadas e o que cada um mede."
tags: [fatores, momentum, valor, carry, baixo-risco, qualidade, anomalias]
x-wiki-asset-class: [quant-acoes, quant-multiativos]
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Referências: fatores e anomalias (momentum, valor, carry, baixo risco, qualidade)

Esta página reúne os artigos que sustentam as estratégias de fator da seção. Os números citados nas outras páginas são **backtests dos autores**, em geral sem custos de transação e com dados que outros pesquisadores já vasculharam muitas vezes. Leia junto com a [metodologia de backtest](metodologia-de-backtest-e-execucao.md).

## Momentum e tendência
| Referência | O que mostra | Página |
|---|---|---|
| Jegadeesh, N. e Titman, S. (1993). "Returns to Buying Winners and Selling Losers". *Journal of Finance* 48(1), 65–91. | Comprar ações que subiram nos últimos 3 a 12 meses e vender as que caíram rende retornos positivos nos 3 a 12 meses seguintes | [momentum cross-section](../trades/momentum-cross-section.md) |
| Carhart, M. (1997). "On Persistence in Mutual Fund Performance". *Journal of Finance* 52(1), 57–82. | Acrescenta o fator momentum (UMD/WML) ao modelo de três fatores | [modelos de fator](../conceitos/modelos-de-fator.md) |
| Moskowitz, T., Ooi, Y. H. e Pedersen, L. H. (2012). "Time Series Momentum". *Journal of Financial Economics* 104(2), 228–250. | Em 58 futuros líquidos, o retorno dos últimos 12 meses de cada ativo prevê o próprio retorno futuro; persistência de 1 a 12 meses e reversão parcial depois | [trend following](../trades/trend-following.md) |
| Hurst, B., Ooi, Y. H. e Pedersen, L. H. (2017). "A Century of Evidence on Trend-Following Investing". *Journal of Portfolio Management* 44(1). | Reconstrói a estratégia desde 1880 em 67 mercados; foi lucrativa na maior parte das décadas e em 8 das 10 piores crises de uma carteira 60/40 (pesquisa da AQR, gestora que vende a estratégia) | [trend following](../trades/trend-following.md) |
| Daniel, K. e Moskowitz, T. (2016). "Momentum Crashes". *Journal of Financial Economics* 122(2), 221–247. | Momentum de ações sofre quedas raras e fortes quando o mercado se recupera depois de um bear market; em mar–mai 2009 o decil perdedor subiu 163% e o vencedor, 8% | [regra](../regras/fatores/momentum-quebra-na-virada-do-mercado.md) |
| Barroso, P. e Santa-Clara, P. (2015). "Momentum Has Its Moments". *Journal of Financial Economics* 116(1), 111–120. | Escalar o momentum pela própria volatilidade recente quase dobra o Sharpe e praticamente elimina os crashes (1927–2011) | [vol targeting](../trades/vol-targeting.md) |

## Valor, qualidade e baixo risco
| Referência | O que mostra | Página |
|---|---|---|
| Fama, E. e French, K. (1993). "Common Risk Factors in the Returns on Stocks and Bonds". *Journal of Financial Economics* 33(1), 3–56. | Modelo de três fatores: mercado, tamanho (SMB) e valor (HML) | [valor](../trades/valor.md) |
| Fama, E. e French, K. (2015). "A Five-Factor Asset Pricing Model". *Journal of Financial Economics* 116(1), 1–22. | Acrescenta lucratividade (RMW) e investimento (CMA); na amostra deles, o HML fica redundante | [modelos de fator](../conceitos/modelos-de-fator.md) |
| Asness, C., Moskowitz, T. e Pedersen, L. H. (2013). "Value and Momentum Everywhere". *Journal of Finance* 68(3), 929–985. | Valor e momentum aparecem em ações de vários países, índices, títulos, moedas e commodities, e são negativamente correlacionados entre si | [multifator](../trades/multifator.md) |
| Frazzini, A. e Pedersen, L. H. (2014). "Betting Against Beta". *Journal of Financial Economics* 111(1), 1–25. | Ativos de beta baixo têm alfa maior que os de beta alto; o fator BAB (comprado em baixo beta alavancado, vendido em alto beta) tem retorno ajustado ao risco positivo | [baixo risco](../trades/baixo-risco.md) |
| Novy-Marx, R. (2013). "The Other Side of Value: The Gross Profitability Premium". *Journal of Financial Economics* 108(1), 1–28. | Lucro bruto sobre ativos prevê retornos tão bem quanto o book-to-market, e os dois se complementam | [qualidade](../trades/qualidade.md) |
| Asness, C., Frazzini, A. e Pedersen, L. H. (2019). "Quality Minus Junk". *Review of Accounting Studies* 24(1), 34–112. | Ações de empresas lucrativas, estáveis, que crescem e pagam dividendos (qualidade) rendem mais que as "junk", ajustando pelo preço | [qualidade](../trades/qualidade.md) |

## Carry, eventos e reversão
| Referência | O que mostra | Página |
|---|---|---|
| Koijen, R., Moskowitz, T., Pedersen, L. H. e Vrugt, E. (2018). "Carry". *Journal of Financial Economics* 127(2), 197–225. | Define carry para qualquer ativo (retorno se os preços não mudarem) e mostra que prevê retornos em ações, títulos, commodities, moedas, crédito e opções; perde em recessões e crises de liquidez | [carry multiativos](../trades/carry-multiativos.md) |
| Brunnermeier, M., Nagel, S. e Pedersen, L. H. (2008). "Carry Trades and Currency Crashes". *NBER Macroeconomics Annual* 23. | O carry de moedas tem assimetria negativa: sobe devagar e cai de uma vez quando a liquidez some | [carry multiativos](../trades/carry-multiativos.md) |
| Bernard, V. e Thomas, J. (1989). "Post-Earnings-Announcement Drift: Delayed Price Response or Risk Premium?". *Journal of Accounting Research* 27 (supl.), 1–36. | Depois de uma surpresa de lucro, o preço continua andando na mesma direção por semanas | [PEAD](../trades/pead.md) |
| Jegadeesh, N. (1990). "Evidence of Predictable Behavior of Security Returns". *Journal of Finance* 45(3), 881–898; Lehmann, B. (1990). "Fads, Martingales, and Market Efficiency". *Quarterly Journal of Economics* 105(1), 1–28. | Retornos de um mês (Jegadeesh) e de uma semana (Lehmann) tendem a se reverter no período seguinte | [reversão de curto prazo](../trades/reversao-curto-prazo.md) |
| Moreira, A. e Muir, T. (2017). "Volatility-Managed Portfolios". *Journal of Finance* 72(4), 1611–1644. | Reduzir a exposição quando a variância recente está alta aumenta o Sharpe de vários fatores | [vol targeting](../trades/vol-targeting.md) |

## Carteira por risco
| Referência | O que mostra | Página |
|---|---|---|
| Asness, C., Frazzini, A. e Pedersen, L. H. (2012). "Leverage Aversion and Risk Parity". *Financial Analysts Journal* 68(1), 47–59. | Investidores que evitam alavancagem pagam caro por ativos arriscados; carteiras de paridade de risco alavancadas tiveram Sharpe maior que 60/40 | [risk parity](../trades/risk-parity.md) |
| Maillard, S., Roncalli, T. e Teïletche, J. (2010). "The Properties of Equally Weighted Risk Contribution Portfolios". *Journal of Portfolio Management* 36(4), 60–70. | Propriedades da carteira com contribuições de risco iguais: fica entre a de variância mínima e a de pesos iguais | [risk parity](../trades/risk-parity.md) |
