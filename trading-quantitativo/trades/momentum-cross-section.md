---
type: Trade Type
title: "Momentum cross-section (vencedores menos perdedores)"
description: "Comprar os ativos que mais subiram nos últimos 12 meses (pulando o último) e vender os que mais caíram. Prêmio documentado em ações desde 1993 e em quase toda classe de ativo."
tags: [momentum, fatores, long-short, acoes]
x-wiki-asset-class: [quant-acoes, quant-multiativos]
sources:
  - id: fatores
    resource: ../fontes/fatores-e-anomalias.md
    title: "Referências de fatores e anomalias"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Momentum cross-section (vencedores menos perdedores)

**Sinal:** retorno acumulado de t−12 a t−1 meses (o mês mais recente é **pulado**, porque nele domina a [reversão de curto prazo](reversao-curto-prazo.md)).

**Montagem:** ordenar o universo pelo sinal; comprar o decil (ou tercil) de cima e vender o de baixo, com pesos iguais ou por valor; rebalancear mensalmente.[^jt1993]

**Evidência:** Jegadeesh e Titman (1993) acharam retornos positivos ao comprar vencedores e vender perdedores de 3–12 meses, mantidos por 3–12 meses. Asness, Moskowitz e Pedersen (2013) encontram o mesmo em ações de vários países, índices, títulos, moedas e commodities.[^amp2013]

**Por que existiria:** subreação a notícias (o preço incorpora a informação devagar) e, depois, excesso de reação. A reversão parcial após 1–3 anos é consistente com isso.

**Riscos:**
- **Crashes** quando o mercado se recupera bruscamente: a perna vendida (perdedores de beta alto) dispara ([regra](../regras/fatores/momentum-quebra-na-virada-do-mercado.md)).
- **Giro alto:** custo relevante, principalmente em small caps.

Implementação: `cross_sectional_momentum_weights` em [`quant.py`](../codigo/quant.py).

[^jt1993]: Jegadeesh e Titman (1993), *Journal of Finance* 48(1).
[^amp2013]: Asness, Moskowitz e Pedersen (2013), *Journal of Finance* 68(3).

## Regras que usam este trade

<!-- regras:auto -->
* [Combine valor e momentum](../regras/fatores/combine-valor-e-momentum.md) - Valor e momentum têm prêmio positivo em quase toda classe de ativo e correlação negativa entre si. A combinação tem Sharpe bem maior e drawdowns menores que cada um isolado.
* [Deflacione o Sharpe pelo número de tentativas](../regras/pesquisa-e-backtest/deflacione-o-sharpe-pelo-numero-de-tentativas.md) - O Sharpe do melhor de N backtests é inflado pela seleção. Compare-o com o Sharpe máximo esperado por acaso e corrija pela assimetria e curtose antes de alocar capital.
* [Dimensione pela volatilidade prevista, com teto de alavancagem](../regras/execucao-e-risco/dimensione-pela-volatilidade.md) - A volatilidade é previsível e o retorno não. Escalar cada posição e a carteira pelo inverso da volatilidade recente mantém o risco estável e, em vários fatores, aumenta o Sharpe.
* [Espere metade do retorno publicado](../regras/pesquisa-e-backtest/espere-decaimento-pos-publicacao.md) - Retornos de anomalias publicadas caem cerca de um quarto fora da amostra original e mais da metade depois da publicação. Planeje com o número descontado.
* [Exija t acima de 3 para um sinal novo](../regras/pesquisa-e-backtest/exija-t-acima-de-3.md) - Com centenas de fatores já testados, o corte usual t > 2 aceita muitos falsos positivos. Um fator novo deveria ter t acima de cerca de 3, e mesmo assim muitos publicados não replicam.
* [Momentum quebra na virada do mercado: reduza depois de quedas fortes](../regras/fatores/momentum-quebra-na-virada-do-mercado.md) - Os grandes crashes do momentum acontecem quando o mercado se recupera após um bear market: os perdedores vendidos disparam. Reduza a exposição quando a volatilidade é alta e o mercado acabou de cair.
* [Os custos decidem a estratégia: giro alto precisa de muito sinal](../regras/execucao-e-risco/custos-decidem-a-estrategia.md) - Muitas anomalias somem depois de custos. Estratégias com giro mensal abaixo de 50% em geral sobrevivem; acima disso, poucas. Use faixas de manutenção para girar menos.
* [Use dados point-in-time e o universo histórico](../regras/pesquisa-e-backtest/use-dados-point-in-time.md) - O erro mais comum de backtest é usar informação que ainda não existia (look-ahead) ou só as empresas que sobreviveram. Use a data de publicação dos dados e a composição histórica do universo.
* [Valide sem vazamento temporal: walk-forward ou CV com purga](../regras/pesquisa-e-backtest/valide-sem-vazamento-temporal.md) - Em séries financeiras, o k-fold comum vaza informação porque os rótulos se sobrepõem no tempo. Use walk-forward ou validação cruzada com purga e embargo, e guarde um período intocado.
<!-- /regras:auto -->
