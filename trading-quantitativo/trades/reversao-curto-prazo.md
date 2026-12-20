---
type: Trade Type
title: "Reversão de curto prazo"
description: "Comprar os ativos que mais caíram na última semana ou mês e vender os que mais subiram. Na prática, é ser pago por fornecer liquidez a quem tem pressa."
tags: [reversao, curto-prazo, liquidez, contrarian]
x-wiki-asset-class: [quant-acoes]
sources:
  - id: fatores
    resource: ../fontes/fatores-e-anomalias.md
    title: "Referências de fatores e anomalias"
  - id: arbest
    resource: ../fontes/arbitragem-estatistica-e-microestrutura.md
    title: "Referências de arbitragem estatística e microestrutura"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Reversão de curto prazo

**Sinal:** retorno da última semana (Lehmann) ou do último mês (Jegadeesh), com sinal trocado; versões modernas usam o retorno residual (sem mercado e setor).[^rev]

**Por que existiria:** quem precisa vender rápido (resgates, margem, rebalanceamento) empurra o preço além do justo; o contrarian fornece liquidez e é pago pela reversão. É a mesma lógica do [market making](market-making.md) em horizonte mais longo.

**Riscos:**
- **Custo:** giro altíssimo; em ações pequenas o retorno bruto some depois dos custos ([regra](../regras/execucao-e-risco/custos-decidem-a-estrategia.md)).
- **Liquidez:** perde quando todo mundo vende ao mesmo tempo, como em agosto de 2007, quando uma estratégia de reversão simulada teve as maiores perdas da semana de 6 de agosto.[^kl2011]
- **Notícia:** se a queda veio de informação real, não reverte. Filtrar por eventos (resultados, notícias) ajuda.

[^rev]: Jegadeesh (1990), *Journal of Finance* 45(3); Lehmann (1990), *Quarterly Journal of Economics* 105(1).
[^kl2011]: Khandani e Lo (2011), *Journal of Financial Markets* 14(1).

## Regras que usam este trade

<!-- regras:auto -->
* [Deflacione o Sharpe pelo número de tentativas](../regras/pesquisa-e-backtest/deflacione-o-sharpe-pelo-numero-de-tentativas.md) - O Sharpe do melhor de N backtests é inflado pela seleção. Compare-o com o Sharpe máximo esperado por acaso e corrija pela assimetria e curtose antes de alocar capital.
* [Espere metade do retorno publicado](../regras/pesquisa-e-backtest/espere-decaimento-pos-publicacao.md) - Retornos de anomalias publicadas caem cerca de um quarto fora da amostra original e mais da metade depois da publicação. Planeje com o número descontado.
* [Estratégias parecidas quebram juntas: limite alavancagem antes da crise](../regras/arbitragem-estatistica/estrategias-parecidas-quebram-juntas.md) - Em agosto de 2007, carteiras quant market-neutral perderam muito em poucos dias porque um grande fundo liquidou posições parecidas. Alavancagem e crowding transformam um risco pequeno em perda grande.
* [Exija t acima de 3 para um sinal novo](../regras/pesquisa-e-backtest/exija-t-acima-de-3.md) - Com centenas de fatores já testados, o corte usual t > 2 aceita muitos falsos positivos. Um fator novo deveria ter t acima de cerca de 3, e mesmo assim muitos publicados não replicam.
* [Market maker ajusta as cotações pelo estoque, não só pelo mid](../regras/execucao-e-risco/market-maker-cota-pelo-estoque.md) - Quem provê liquidez deve deslocar bid e ask contra o estoque acumulado (preço de reserva) e alargar o spread com volatilidade e incerteza. Cotar sempre em torno do mid acumula risco direcional.
* [Neutralize mercado e setor antes de operar reversão](../regras/arbitragem-estatistica/neutralize-fatores-antes-de-reverter.md) - A reversão à média funciona no resíduo, não no preço bruto. Tire o mercado e os fatores setoriais de cada ação antes de calcular o sinal, e hedgeie com eles na carteira.
* [Os custos decidem a estratégia: giro alto precisa de muito sinal](../regras/execucao-e-risco/custos-decidem-a-estrategia.md) - Muitas anomalias somem depois de custos. Estratégias com giro mensal abaixo de 50% em geral sobrevivem; acima disso, poucas. Use faixas de manutenção para girar menos.
* [Use dados point-in-time e o universo histórico](../regras/pesquisa-e-backtest/use-dados-point-in-time.md) - O erro mais comum de backtest é usar informação que ainda não existia (look-ahead) ou só as empresas que sobreviveram. Use a data de publicação dos dados e a composição histórica do universo.
* [Valide sem vazamento temporal: walk-forward ou CV com purga](../regras/pesquisa-e-backtest/valide-sem-vazamento-temporal.md) - Em séries financeiras, o k-fold comum vaza informação porque os rótulos se sobrepõem no tempo. Use walk-forward ou validação cruzada com purga e embargo, e guarde um período intocado.
<!-- /regras:auto -->
