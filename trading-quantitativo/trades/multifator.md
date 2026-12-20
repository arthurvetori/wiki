---
type: Trade Type
title: "Carteira multifator (valor + momentum + carry + qualidade)"
description: "Combinar fatores com correlação baixa ou negativa num só portfólio. Valor e momentum são negativamente correlacionados, então a combinação tem Sharpe maior e drawdowns menores que cada um."
tags: [multifator, valor, momentum, diversificacao, fatores]
x-wiki-asset-class: [quant-acoes, quant-multiativos]
sources:
  - id: fatores
    resource: ../fontes/fatores-e-anomalias.md
    title: "Referências de fatores e anomalias"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Carteira multifator (valor + momentum + carry + qualidade)

**Ideia:** cada fator tem Sharpe modesto (0,3–0,6) e longos períodos ruins. Como as correlações entre eles são baixas, e entre valor e momentum é negativa, a carteira combinada é muito mais estável.[^amp2013]

**Duas formas de montar:**
| Forma | Como | Vantagem | Desvantagem |
|---|---|---|---|
| **Mix** | carteiras separadas, uma por fator, somadas | transparente, fácil de atribuir | pernas se anulam (compra num fator, vende noutro) e o custo é pago duas vezes |
| **Integrada** | um score composto por ativo, uma única carteira | evita trades que se anulam, mais exposição líquida aos fatores | mais difícil de explicar e de atribuir |

**Pesos:** iguais em risco é o ponto de partida robusto; otimizar pelos Sharpes históricos concentra no fator que mais "funcionou" no backtest e convida ao overfitting.

**Riscos:** crowding (todo mundo tem a mesma combinação) e episódios em que vários fatores perdem juntos, como em agosto de 2007 ([regra](../regras/arbitragem-estatistica/estrategias-parecidas-quebram-juntas.md)).

[^amp2013]: Asness, Moskowitz e Pedersen (2013), *Journal of Finance* 68(3).

## Regras que usam este trade

<!-- regras:auto -->
* [Combine valor e momentum](../regras/fatores/combine-valor-e-momentum.md) - Valor e momentum têm prêmio positivo em quase toda classe de ativo e correlação negativa entre si. A combinação tem Sharpe bem maior e drawdowns menores que cada um isolado.
* [Deflacione o Sharpe pelo número de tentativas](../regras/pesquisa-e-backtest/deflacione-o-sharpe-pelo-numero-de-tentativas.md) - O Sharpe do melhor de N backtests é inflado pela seleção. Compare-o com o Sharpe máximo esperado por acaso e corrija pela assimetria e curtose antes de alocar capital.
* [Espere metade do retorno publicado](../regras/pesquisa-e-backtest/espere-decaimento-pos-publicacao.md) - Retornos de anomalias publicadas caem cerca de um quarto fora da amostra original e mais da metade depois da publicação. Planeje com o número descontado.
* [Estratégias parecidas quebram juntas: limite alavancagem antes da crise](../regras/arbitragem-estatistica/estrategias-parecidas-quebram-juntas.md) - Em agosto de 2007, carteiras quant market-neutral perderam muito em poucos dias porque um grande fundo liquidou posições parecidas. Alavancagem e crowding transformam um risco pequeno em perda grande.
* [Exija t acima de 3 para um sinal novo](../regras/pesquisa-e-backtest/exija-t-acima-de-3.md) - Com centenas de fatores já testados, o corte usual t > 2 aceita muitos falsos positivos. Um fator novo deveria ter t acima de cerca de 3, e mesmo assim muitos publicados não replicam.
* [Os custos decidem a estratégia: giro alto precisa de muito sinal](../regras/execucao-e-risco/custos-decidem-a-estrategia.md) - Muitas anomalias somem depois de custos. Estratégias com giro mensal abaixo de 50% em geral sobrevivem; acima disso, poucas. Use faixas de manutenção para girar menos.
* [Use dados point-in-time e o universo histórico](../regras/pesquisa-e-backtest/use-dados-point-in-time.md) - O erro mais comum de backtest é usar informação que ainda não existia (look-ahead) ou só as empresas que sobreviveram. Use a data de publicação dos dados e a composição histórica do universo.
* [Use uma fração de Kelly, nunca o Kelly cheio](../regras/execucao-e-risco/use-fracao-de-kelly.md) - Kelly maximiza o crescimento se μ e σ forem conhecidos. Como μ é estimado com muito erro, apostar o Kelly cheio leva facilmente a 2× Kelly, onde o crescimento é zero. Use metade ou menos.
* [Valide sem vazamento temporal: walk-forward ou CV com purga](../regras/pesquisa-e-backtest/valide-sem-vazamento-temporal.md) - Em séries financeiras, o k-fold comum vaza informação porque os rótulos se sobrepõem no tempo. Use walk-forward ou validação cruzada com purga e embargo, e guarde um período intocado.
<!-- /regras:auto -->
