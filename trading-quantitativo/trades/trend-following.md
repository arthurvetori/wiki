---
type: Trade Type
title: "Trend following (time-series momentum)"
description: "Ficar comprado em cada mercado cujo retorno recente foi positivo e vendido nos negativos, com tamanho inverso à volatilidade. A estratégia típica dos CTAs, com bom histórico em crises longas."
tags: [trend-following, time-series-momentum, ctas, futuros, managed-futures]
x-wiki-asset-class: [quant-multiativos]
sources:
  - id: fatores
    resource: ../fontes/fatores-e-anomalias.md
    title: "Referências de fatores e anomalias"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Trend following (time-series momentum)

**Sinal:** o sinal do retorno de cada ativo contra **ele mesmo** (não contra os outros, como no [cross-section](momentum-cross-section.md)). Variantes: retorno de 1, 3 e 12 meses combinados, cruzamento de médias móveis, rompimento de máximas.

**Montagem (MOP, 2012):** posição = sinal(retorno 12 meses) × 40% / volatilidade ex-ante do ativo, em futuros de ações, títulos, moedas e commodities; carteira com pesos iguais entre ativos.[^mop2012]

**Evidência:**
- Em 58 futuros, o retorno de 12 meses previu positivamente o retorno seguinte em **todos** os contratos; o efeito dura até 12 meses e reverte parcialmente depois.[^mop2012]
- Hurst, Ooi e Pedersen reconstroem a estratégia desde 1880, com resultado positivo na maioria das décadas e em 8 das 10 piores crises de uma carteira 60/40.[^hop2017]

**Perfil:** muitas perdas pequenas e poucos ganhos grandes; retorno parecido com o de comprar um straddle ("convexidade"). Sofre em mercados laterais com reversões bruscas.

Implementação: `tsmom_positions` em [`quant.py`](../codigo/quant.py).

[^mop2012]: Moskowitz, Ooi e Pedersen (2012), *Journal of Financial Economics* 104(2).
[^hop2017]: Hurst, Ooi e Pedersen (2017), *Journal of Portfolio Management* 44(1).

## Regras que usam este trade

<!-- regras:auto -->
* [Carry ganha devagar e perde em crises de liquidez: diversifique e limite](../regras/fatores/carry-perde-em-crises-de-liquidez.md) - Carry tem prêmio em todas as classes, mas as quedas coincidem com recessões globais e crises de liquidez, quando tudo perde junto. Diversifique entre classes e combine com tendência.
* [Deflacione o Sharpe pelo número de tentativas](../regras/pesquisa-e-backtest/deflacione-o-sharpe-pelo-numero-de-tentativas.md) - O Sharpe do melhor de N backtests é inflado pela seleção. Compare-o com o Sharpe máximo esperado por acaso e corrija pela assimetria e curtose antes de alocar capital.
* [Dimensione pela volatilidade prevista, com teto de alavancagem](../regras/execucao-e-risco/dimensione-pela-volatilidade.md) - A volatilidade é previsível e o retorno não. Escalar cada posição e a carteira pelo inverso da volatilidade recente mantém o risco estável e, em vários fatores, aumenta o Sharpe.
* [Espere metade do retorno publicado](../regras/pesquisa-e-backtest/espere-decaimento-pos-publicacao.md) - Retornos de anomalias publicadas caem cerca de um quarto fora da amostra original e mais da metade depois da publicação. Planeje com o número descontado.
* [Exija t acima de 3 para um sinal novo](../regras/pesquisa-e-backtest/exija-t-acima-de-3.md) - Com centenas de fatores já testados, o corte usual t > 2 aceita muitos falsos positivos. Um fator novo deveria ter t acima de cerca de 3, e mesmo assim muitos publicados não replicam.
* [Use dados point-in-time e o universo histórico](../regras/pesquisa-e-backtest/use-dados-point-in-time.md) - O erro mais comum de backtest é usar informação que ainda não existia (look-ahead) ou só as empresas que sobreviveram. Use a data de publicação dos dados e a composição histórica do universo.
* [Use trend following como proteção em crises longas, não em quedas instantâneas](../regras/fatores/tendencia-protege-em-crises-longas.md) - Trend following historicamente ganhou nas grandes crises que duram meses, porque tem tempo de virar vendido. Em quedas de um dia (gap) não protege. Use como diversificador, não como seguro.
* [Use uma fração de Kelly, nunca o Kelly cheio](../regras/execucao-e-risco/use-fracao-de-kelly.md) - Kelly maximiza o crescimento se μ e σ forem conhecidos. Como μ é estimado com muito erro, apostar o Kelly cheio leva facilmente a 2× Kelly, onde o crescimento é zero. Use metade ou menos.
* [Valide sem vazamento temporal: walk-forward ou CV com purga](../regras/pesquisa-e-backtest/valide-sem-vazamento-temporal.md) - Em séries financeiras, o k-fold comum vaza informação porque os rótulos se sobrepõem no tempo. Use walk-forward ou validação cruzada com purga e embargo, e guarde um período intocado.
* [Venda de volatilidade se dimensiona pela cauda, não pelo Sharpe](../regras/execucao-e-risco/venda-de-vol-se-dimensiona-pela-cauda.md) - Vender variância tem Sharpe histórico alto porque as perdas são raras. Dimensione pela perda num choque extremo (VIX dobrando ou triplicando num dia) e prefira estruturas com perda limitada.
<!-- /regras:auto -->
