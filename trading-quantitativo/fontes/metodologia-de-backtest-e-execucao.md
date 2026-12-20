---
type: Source
title: "Referências: metodologia de backtest, overfitting, custos e dimensionamento"
description: "Artigos e livros sobre como testar estratégias sem se enganar (múltiplos testes, Sharpe deflacionado, validação), o decaimento depois da publicação, custos de transação e o critério de Kelly."
tags: [backtest, overfitting, multiplos-testes, sharpe, custos, kelly]
x-wiki-asset-class: [quant-acoes, quant-multiativos]
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Referências: metodologia de backtest, overfitting, custos e dimensionamento

## Overfitting e múltiplos testes
| Referência | O que mostra | Página |
|---|---|---|
| Harvey, C., Liu, Y. e Zhu, H. (2016). "...and the Cross-Section of Expected Returns". *Review of Financial Studies* 29(1), 5–68. | Com centenas de fatores testados, o corte usual t > 2 é baixo demais; um fator novo deveria ter t acima de cerca de 3,0 | [regra](../regras/pesquisa-e-backtest/exija-t-acima-de-3.md) |
| Bailey, D. e López de Prado, M. (2014). "The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting, and Non-Normality". *Journal of Portfolio Management* 40(5), 94–107. | Sharpe deflacionado: desconta o número de tentativas e a não normalidade dos retornos | [overfitting](../conceitos/overfitting-e-multiplos-testes.md) |
| Bailey, D., Borwein, J., López de Prado, M. e Zhu, Q. J. (2017). "The Probability of Backtest Overfitting". *Journal of Computational Finance* 20(4). | Estima a probabilidade de o melhor backtest dentro da amostra ficar abaixo da mediana fora dela (validação cruzada combinatória simétrica) | [overfitting](../conceitos/overfitting-e-multiplos-testes.md) |
| López de Prado, M. (2018). *Advances in Financial Machine Learning*. Wiley. | Validação cruzada com purga e embargo, rótulos de barreira tripla, meta-labeling e o aviso de que o backtest não é ferramenta de pesquisa | [validação](../conceitos/validacao-walk-forward-e-cv-purgada.md) |
| Lo, A. (2002). "The Statistics of Sharpe Ratios". *Financial Analysts Journal* 58(4), 36–52. | Erro-padrão do Sharpe e o viés de anualizar com √12 quando há autocorrelação | [métricas](../conceitos/metricas-de-desempenho.md) |

## Replicação e decaimento
| Referência | O que mostra | Página |
|---|---|---|
| McLean, R. D. e Pontiff, J. (2016). "Does Academic Research Destroy Stock Return Predictability?". *Journal of Finance* 71(1), 5–32. | Em 97 preditores, os retornos ficam 26% menores fora da amostra e 58% menores depois da publicação | [regra](../regras/pesquisa-e-backtest/espere-decaimento-pos-publicacao.md) |
| Hou, K., Xue, C. e Zhang, L. (2020). "Replicating Anomalies". *Review of Financial Studies* 33(5), 2019–2133. | Com pesos por valor de mercado e sem microcaps, a maioria de 452 anomalias não passa nem no corte t > 1,96 | [regra](../regras/pesquisa-e-backtest/exija-t-acima-de-3.md) |
| Jensen, T., Kelly, B. e Pedersen, L. H. (2023). "Is There a Replication Crisis in Finance?". *Journal of Finance* 78(5), 2465–2518. | Contraponto: com um modelo bayesiano e agrupando fatores parecidos, a maioria dos fatores replica e funciona fora dos EUA | [regra](../regras/pesquisa-e-backtest/exija-t-acima-de-3.md) |

## Custos, capacidade e gestão ativa
| Referência | O que mostra | Página |
|---|---|---|
| Novy-Marx, R. e Velikov, M. (2016). "A Taxonomy of Anomalies and Their Trading Costs". *Review of Financial Studies* 29(1), 104–147. | Anomalias com giro mensal abaixo de 50% em geral sobrevivem aos custos; poucas acima disso; a faixa de compra e manutenção (buy/hold spread) é a melhor mitigação | [regra](../regras/execucao-e-risco/custos-decidem-a-estrategia.md) |
| Frazzini, A., Israel, R. e Moskowitz, T. (2018). "Trading Costs". Working paper, SSRN 3229719. | Com quase um trilhão de dólares em ordens reais de uma gestora, os custos medidos são menores que as estimativas acadêmicas, e a capacidade dos fatores maiores | [custos e impacto](../conceitos/custos-de-transacao-e-impacto.md) |
| Bouchaud, J.-P., Bonart, J., Donier, J. e Gould, M. (2018). *Trades, Quotes and Prices*. Cambridge University Press. | Evidência empírica da lei da raiz quadrada do impacto de mercado | [custos e impacto](../conceitos/custos-de-transacao-e-impacto.md) |
| Grinold, R. (1989). "The Fundamental Law of Active Management". *Journal of Portfolio Management* 15(3), 30–37; Grinold, R. e Kahn, R. (2000). *Active Portfolio Management*, 2ª ed. McGraw-Hill. | IR ≈ IC·√(amplitude): muita aposta pequena e independente vale tanto quanto pouca aposta boa | [lei fundamental](../conceitos/lei-fundamental-da-gestao-ativa.md) |
| Kelly, J. (1956). "A New Interpretation of Information Rate". *Bell System Technical Journal* 35(4); Thorp, E. (2006). "The Kelly Criterion in Blackjack, Sports Betting and the Stock Market", em *Handbook of Asset and Liability Management*, vol. 1. | A fração que maximiza o crescimento de longo prazo e por que usar frações dela | [dimensionamento](../conceitos/dimensionamento-de-posicao.md) |
