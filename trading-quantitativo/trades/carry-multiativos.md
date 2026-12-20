---
type: Trade Type
title: "Carry multiativos"
description: "Comprar os ativos com maior carry (o retorno se os preços não mudarem) e vender os de menor, em moedas, títulos, índices e commodities. Paga bem em tempos calmos e perde junto em crises."
tags: [carry, fatores, moedas, futuros, multiativos]
x-wiki-asset-class: [quant-multiativos]
sources:
  - id: fatores
    resource: ../fontes/fatores-e-anomalias.md
    title: "Referências de fatores e anomalias"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Carry multiativos

**Definição (KMPV, 2018):** o carry de um futuro é o retorno obtido se o preço à vista não mudar: `C = (S − F)/F`. Em cada classe:[^kmpv]
- **Moedas:** diferencial de juros.
- **Títulos:** inclinação da curva mais roll-down.
- **Índices de ações:** dividend yield menos juros.
- **Commodities:** inclinação da curva de futuros (backwardation dá carry positivo).

**Montagem:** ordenar por carry dentro de cada classe e montar long-short neutro, ou usar o sinal do carry em cada ativo (versão série temporal).

**Evidência:** carry prevê retornos em todas as classes testadas e não é explicado por valor ou momentum.[^kmpv]

**Riscos:** **assimetria negativa**: o carry de moedas sobe devagar e cai de uma vez quando a liquidez some (Brunnermeier, Nagel e Pedersen, 2008).[^bnp] As quedas de carry nas várias classes coincidem com recessões globais e crises de liquidez ([regra](../regras/fatores/carry-perde-em-crises-de-liquidez.md)).

Veja também o carry de câmbio e de juros emergentes em [macro-trading](../../macro-trading/index.md).

[^kmpv]: Koijen, Moskowitz, Pedersen e Vrugt (2018), *Journal of Financial Economics* 127(2).
[^bnp]: Brunnermeier, Nagel e Pedersen (2008), *NBER Macroeconomics Annual* 23.

## Regras que usam este trade

<!-- regras:auto -->
* [Carry ganha devagar e perde em crises de liquidez: diversifique e limite](../regras/fatores/carry-perde-em-crises-de-liquidez.md) - Carry tem prêmio em todas as classes, mas as quedas coincidem com recessões globais e crises de liquidez, quando tudo perde junto. Diversifique entre classes e combine com tendência.
* [Deflacione o Sharpe pelo número de tentativas](../regras/pesquisa-e-backtest/deflacione-o-sharpe-pelo-numero-de-tentativas.md) - O Sharpe do melhor de N backtests é inflado pela seleção. Compare-o com o Sharpe máximo esperado por acaso e corrija pela assimetria e curtose antes de alocar capital.
* [Espere metade do retorno publicado](../regras/pesquisa-e-backtest/espere-decaimento-pos-publicacao.md) - Retornos de anomalias publicadas caem cerca de um quarto fora da amostra original e mais da metade depois da publicação. Planeje com o número descontado.
* [Exija t acima de 3 para um sinal novo](../regras/pesquisa-e-backtest/exija-t-acima-de-3.md) - Com centenas de fatores já testados, o corte usual t > 2 aceita muitos falsos positivos. Um fator novo deveria ter t acima de cerca de 3, e mesmo assim muitos publicados não replicam.
* [Use dados point-in-time e o universo histórico](../regras/pesquisa-e-backtest/use-dados-point-in-time.md) - O erro mais comum de backtest é usar informação que ainda não existia (look-ahead) ou só as empresas que sobreviveram. Use a data de publicação dos dados e a composição histórica do universo.
* [Use uma fração de Kelly, nunca o Kelly cheio](../regras/execucao-e-risco/use-fracao-de-kelly.md) - Kelly maximiza o crescimento se μ e σ forem conhecidos. Como μ é estimado com muito erro, apostar o Kelly cheio leva facilmente a 2× Kelly, onde o crescimento é zero. Use metade ou menos.
* [Valide sem vazamento temporal: walk-forward ou CV com purga](../regras/pesquisa-e-backtest/valide-sem-vazamento-temporal.md) - Em séries financeiras, o k-fold comum vaza informação porque os rótulos se sobrepõem no tempo. Use walk-forward ou validação cruzada com purga e embargo, e guarde um período intocado.
<!-- /regras:auto -->
