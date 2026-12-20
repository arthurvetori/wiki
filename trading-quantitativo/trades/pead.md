---
type: Trade Type
title: "Drift pós-resultado (PEAD)"
description: "Comprar ações logo após surpresas positivas de lucro e vender após surpresas negativas, porque o preço continua andando na direção da surpresa por semanas."
tags: [pead, resultados, eventos, surpresa-de-lucro]
x-wiki-asset-class: [quant-acoes]
sources:
  - id: fatores
    resource: ../fontes/fatores-e-anomalias.md
    title: "Referências de fatores e anomalias"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Drift pós-resultado (PEAD)

**Sinal:** surpresa de lucro padronizada (SUE): lucro anunciado menos o esperado (consenso de analistas ou modelo do mesmo trimestre do ano anterior), dividido pelo desvio histórico. Alternativa: o retorno anormal nos dias do anúncio.

**Montagem:** comprar o decil de surpresa mais positiva e vender o mais negativo após o anúncio; manter por 60 dias úteis ou até o próximo resultado.

**Evidência:** Bernard e Thomas (1989) mostram que o drift continua por semanas e se concentra em parte nos anúncios seguintes, como se o mercado não percebesse que as surpresas são autocorrelacionadas.[^bt1989]

**Riscos:** o efeito encolheu com a tecnologia e é mais forte em ações pequenas e pouco cobertas, onde os custos são maiores; dados de consenso com datas corretas são essenciais ([vieses](../conceitos/vieses-de-backtest.md)).

[^bt1989]: Bernard e Thomas (1989), *Journal of Accounting Research* 27 (supl.).

## Regras que usam este trade

<!-- regras:auto -->
* [Deflacione o Sharpe pelo número de tentativas](../regras/pesquisa-e-backtest/deflacione-o-sharpe-pelo-numero-de-tentativas.md) - O Sharpe do melhor de N backtests é inflado pela seleção. Compare-o com o Sharpe máximo esperado por acaso e corrija pela assimetria e curtose antes de alocar capital.
* [Espere metade do retorno publicado](../regras/pesquisa-e-backtest/espere-decaimento-pos-publicacao.md) - Retornos de anomalias publicadas caem cerca de um quarto fora da amostra original e mais da metade depois da publicação. Planeje com o número descontado.
* [Exija t acima de 3 para um sinal novo](../regras/pesquisa-e-backtest/exija-t-acima-de-3.md) - Com centenas de fatores já testados, o corte usual t > 2 aceita muitos falsos positivos. Um fator novo deveria ter t acima de cerca de 3, e mesmo assim muitos publicados não replicam.
* [Os custos decidem a estratégia: giro alto precisa de muito sinal](../regras/execucao-e-risco/custos-decidem-a-estrategia.md) - Muitas anomalias somem depois de custos. Estratégias com giro mensal abaixo de 50% em geral sobrevivem; acima disso, poucas. Use faixas de manutenção para girar menos.
* [Use dados point-in-time e o universo histórico](../regras/pesquisa-e-backtest/use-dados-point-in-time.md) - O erro mais comum de backtest é usar informação que ainda não existia (look-ahead) ou só as empresas que sobreviveram. Use a data de publicação dos dados e a composição histórica do universo.
* [Valide sem vazamento temporal: walk-forward ou CV com purga](../regras/pesquisa-e-backtest/valide-sem-vazamento-temporal.md) - Em séries financeiras, o k-fold comum vaza informação porque os rótulos se sobrepõem no tempo. Use walk-forward ou validação cruzada com purga e embargo, e guarde um período intocado.
<!-- /regras:auto -->
