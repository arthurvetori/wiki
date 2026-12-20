---
type: Trade Type
title: "Pairs trading"
description: "Achar dois ativos que andam juntos, esperar o spread entre eles se abrir e apostar que volta: compra o barato e vende o caro. A forma mais simples de arbitragem estatística."
tags: [pares, arbitragem-estatistica, reversao-a-media, cointegracao]
x-wiki-asset-class: [quant-acoes]
sources:
  - id: arbest
    resource: ../fontes/arbitragem-estatistica-e-microestrutura.md
    title: "Referências de arbitragem estatística e microestrutura"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Pairs trading

**Seleção dos pares:**
- **Distância** (Gatev et al., 2006): normalizar os preços no período de formação (12 meses) e escolher os pares com menor soma dos quadrados das diferenças.[^ggr]
- **Cointegração** (Engle-Granger): pares cujo spread `y − βx` é estacionário; dá a razão de hedge β ([conceito](../conceitos/cointegracao-e-ornstein-uhlenbeck.md)).
- **Fundamental:** mesmo setor, mesma cadeia, classes diferentes da mesma empresa, ADR e ação local.

**Regras de operação (GGR):** abrir quando o spread normalizado se afasta 2 desvios-padrão do histórico; fechar quando os preços se cruzam; encerrar no fim do período de operação (6 meses).

**Evidência:** até cerca de 11% ao ano de excesso nos EUA de 1962 a 2002;[^ggr] o retorno caiu muito depois (cerca de 0,24% ao mês em 2003–2009), principalmente porque mais pares divergiam e não voltavam.[^df2010]

**Riscos:** quebra da relação (fusão, mudança de negócio), short squeeze na perna vendida, custos de aluguel, e muitos pares parecidos quebrando juntos.

Implementação: `distance_pairs`, `hedge_ratio`, `pairs_backtest` em [`quant.py`](../codigo/quant.py).

[^ggr]: Gatev, Goetzmann e Rouwenhorst (2006), *Review of Financial Studies* 19(3).
[^df2010]: Do e Faff (2010), *Financial Analysts Journal* 66(4).

## Regras que usam este trade

<!-- regras:auto -->
* [Deflacione o Sharpe pelo número de tentativas](../regras/pesquisa-e-backtest/deflacione-o-sharpe-pelo-numero-de-tentativas.md) - O Sharpe do melhor de N backtests é inflado pela seleção. Compare-o com o Sharpe máximo esperado por acaso e corrija pela assimetria e curtose antes de alocar capital.
* [Espere metade do retorno publicado](../regras/pesquisa-e-backtest/espere-decaimento-pos-publicacao.md) - Retornos de anomalias publicadas caem cerca de um quarto fora da amostra original e mais da metade depois da publicação. Planeje com o número descontado.
* [Estratégias parecidas quebram juntas: limite alavancagem antes da crise](../regras/arbitragem-estatistica/estrategias-parecidas-quebram-juntas.md) - Em agosto de 2007, carteiras quant market-neutral perderam muito em poucos dias porque um grande fundo liquidou posições parecidas. Alavancagem e crowding transformam um risco pequeno em perda grande.
* [Exija t acima de 3 para um sinal novo](../regras/pesquisa-e-backtest/exija-t-acima-de-3.md) - Com centenas de fatores já testados, o corte usual t > 2 aceita muitos falsos positivos. Um fator novo deveria ter t acima de cerca de 3, e mesmo assim muitos publicados não replicam.
* [Neutralize mercado e setor antes de operar reversão](../regras/arbitragem-estatistica/neutralize-fatores-antes-de-reverter.md) - A reversão à média funciona no resíduo, não no preço bruto. Tire o mercado e os fatores setoriais de cada ação antes de calcular o sinal, e hedgeie com eles na carteira.
* [Pares exigem cointegração testada, stop e saída por tempo](../regras/arbitragem-estatistica/pares-exigem-cointegracao-e-stop.md) - Correlação alta não faz um par. Exija spread estacionário com meia-vida curta, e saia quando o spread passar de um limite ou não reverter em poucas meias-vidas: é assim que se perde em pares.
* [Use dados point-in-time e o universo histórico](../regras/pesquisa-e-backtest/use-dados-point-in-time.md) - O erro mais comum de backtest é usar informação que ainda não existia (look-ahead) ou só as empresas que sobreviveram. Use a data de publicação dos dados e a composição histórica do universo.
* [Valide sem vazamento temporal: walk-forward ou CV com purga](../regras/pesquisa-e-backtest/valide-sem-vazamento-temporal.md) - Em séries financeiras, o k-fold comum vaza informação porque os rótulos se sobrepõem no tempo. Use walk-forward ou validação cruzada com purga e embargo, e guarde um período intocado.
<!-- /regras:auto -->
