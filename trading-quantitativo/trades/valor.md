---
type: Trade Type
title: "Valor (barato menos caro)"
description: "Comprar ativos baratos por algum múltiplo fundamental e vender os caros. Em ações: book-to-market, lucro, fluxo de caixa. Em outras classes: câmbio real, rendimento real, reversão de 5 anos."
tags: [valor, hml, fama-french, fatores]
x-wiki-asset-class: [quant-acoes, quant-multiativos]
sources:
  - id: fatores
    resource: ../fontes/fatores-e-anomalias.md
    title: "Referências de fatores e anomalias"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Valor (barato menos caro)

**Sinal (ações):** book-to-market (HML de Fama-French), lucro/preço, fluxo de caixa/preço, EBITDA/EV, geralmente combinados. Compare dentro do setor para não virar aposta setorial.[^ff1993]

**Sinal (outras classes):** em AMP (2013), retorno negativo dos últimos 5 anos para índices, commodities e moedas, câmbio real para moedas e rendimento real para títulos.[^amp2013]

**Evidência:** prêmio forte no século XX nos EUA e em outros países; desempenho muito fraco de 2007 a 2020, com recuperação em 2021–22. Fama e French (2015) mostram que, com lucratividade e investimento no modelo, o HML fica redundante na amostra deles.

**Por que existiria:** risco (empresas baratas são frágeis em recessões) ou comportamento (investidores extrapolam crescimento passado).

**Riscos:** longos períodos de desempenho ruim ("value trap" em escala de fator); concentração em setores em declínio; correlação negativa com momentum, o que torna a combinação valiosa ([multifator](multifator.md)).

[^ff1993]: Fama e French (1993), *Journal of Financial Economics* 33(1).
[^amp2013]: Asness, Moskowitz e Pedersen (2013), *Journal of Finance* 68(3).

## Regras que usam este trade

<!-- regras:auto -->
* [Combine valor e momentum](../regras/fatores/combine-valor-e-momentum.md) - Valor e momentum têm prêmio positivo em quase toda classe de ativo e correlação negativa entre si. A combinação tem Sharpe bem maior e drawdowns menores que cada um isolado.
* [Deflacione o Sharpe pelo número de tentativas](../regras/pesquisa-e-backtest/deflacione-o-sharpe-pelo-numero-de-tentativas.md) - O Sharpe do melhor de N backtests é inflado pela seleção. Compare-o com o Sharpe máximo esperado por acaso e corrija pela assimetria e curtose antes de alocar capital.
* [Espere metade do retorno publicado](../regras/pesquisa-e-backtest/espere-decaimento-pos-publicacao.md) - Retornos de anomalias publicadas caem cerca de um quarto fora da amostra original e mais da metade depois da publicação. Planeje com o número descontado.
* [Exija t acima de 3 para um sinal novo](../regras/pesquisa-e-backtest/exija-t-acima-de-3.md) - Com centenas de fatores já testados, o corte usual t > 2 aceita muitos falsos positivos. Um fator novo deveria ter t acima de cerca de 3, e mesmo assim muitos publicados não replicam.
* [Use dados point-in-time e o universo histórico](../regras/pesquisa-e-backtest/use-dados-point-in-time.md) - O erro mais comum de backtest é usar informação que ainda não existia (look-ahead) ou só as empresas que sobreviveram. Use a data de publicação dos dados e a composição histórica do universo.
* [Valide sem vazamento temporal: walk-forward ou CV com purga](../regras/pesquisa-e-backtest/valide-sem-vazamento-temporal.md) - Em séries financeiras, o k-fold comum vaza informação porque os rótulos se sobrepõem no tempo. Use walk-forward ou validação cruzada com purga e embargo, e guarde um período intocado.
<!-- /regras:auto -->
