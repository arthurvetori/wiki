---
type: Trade Type
title: "Qualidade (quality minus junk)"
description: "Comprar empresas lucrativas, estáveis, com balanço sólido e crescimento, e vender as de baixa qualidade, ajustando pelo preço. Tende a ir bem quando o mercado cai."
tags: [qualidade, qmj, lucratividade, fatores]
x-wiki-asset-class: [quant-acoes]
sources:
  - id: fatores
    resource: ../fontes/fatores-e-anomalias.md
    title: "Referências de fatores e anomalias"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Qualidade (quality minus junk)

**Sinal:** combinação de métricas (AFP, 2019):[^qmj]
- **lucratividade:** lucro bruto/ativos, ROE, ROA, margem, fluxo de caixa sobre ativos (Novy-Marx, 2013, mostra que o lucro bruto sobre ativos sozinho prevê retornos);[^nm2013]
- **crescimento** da lucratividade;
- **segurança:** beta baixo, alavancagem baixa, lucros estáveis;
- **payout:** pouca emissão líquida de ações.

**Montagem:** long-short neutro por setor. Como empresas de qualidade costumam ser caras, o sinal funciona melhor **junto com valor** (qualidade a preço razoável).

**Evidência:** retorno ajustado ao risco positivo em ações dos EUA e de 24 países; o fator tende a ganhar em quedas de mercado ("flight to quality").[^qmj]

**Riscos:** sobreposição com baixo risco e com o RMW de Fama-French; pode ficar caro quando todo mundo procura qualidade.

[^qmj]: Asness, Frazzini e Pedersen (2019), *Review of Accounting Studies* 24(1).
[^nm2013]: Novy-Marx (2013), *Journal of Financial Economics* 108(1).

## Regras que usam este trade

<!-- regras:auto -->
* [Deflacione o Sharpe pelo número de tentativas](../regras/pesquisa-e-backtest/deflacione-o-sharpe-pelo-numero-de-tentativas.md) - O Sharpe do melhor de N backtests é inflado pela seleção. Compare-o com o Sharpe máximo esperado por acaso e corrija pela assimetria e curtose antes de alocar capital.
* [Espere metade do retorno publicado](../regras/pesquisa-e-backtest/espere-decaimento-pos-publicacao.md) - Retornos de anomalias publicadas caem cerca de um quarto fora da amostra original e mais da metade depois da publicação. Planeje com o número descontado.
* [Exija t acima de 3 para um sinal novo](../regras/pesquisa-e-backtest/exija-t-acima-de-3.md) - Com centenas de fatores já testados, o corte usual t > 2 aceita muitos falsos positivos. Um fator novo deveria ter t acima de cerca de 3, e mesmo assim muitos publicados não replicam.
* [Use dados point-in-time e o universo histórico](../regras/pesquisa-e-backtest/use-dados-point-in-time.md) - O erro mais comum de backtest é usar informação que ainda não existia (look-ahead) ou só as empresas que sobreviveram. Use a data de publicação dos dados e a composição histórica do universo.
* [Valide sem vazamento temporal: walk-forward ou CV com purga](../regras/pesquisa-e-backtest/valide-sem-vazamento-temporal.md) - Em séries financeiras, o k-fold comum vaza informação porque os rótulos se sobrepõem no tempo. Use walk-forward ou validação cruzada com purga e embargo, e guarde um período intocado.
<!-- /regras:auto -->
