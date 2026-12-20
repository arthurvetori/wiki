---
type: Trade Type
title: "Arbitragem estatística por resíduos (PCA ou ETFs)"
description: "Generalização de pares: tirar de cada ação a parte explicada por fatores (componentes principais ou ETFs setoriais) e apostar na reversão do resíduo. Carteira grande, neutra a mercado e setor."
tags: [stat-arb, pca, residuos, ornstein-uhlenbeck, market-neutral]
x-wiki-asset-class: [quant-acoes]
sources:
  - id: arbest
    resource: ../fontes/arbitragem-estatistica-e-microestrutura.md
    title: "Referências de arbitragem estatística e microestrutura"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Arbitragem estatística por resíduos (PCA ou ETFs)

**Montagem (Avellaneda e Lee, 2010):**[^al2010]
1. Regredir os retornos de cada ação nos fatores: os primeiros componentes principais da matriz de correlação ou o ETF do setor.
2. Somar os resíduos para obter um nível X e ajustá-lo a um Ornstein-Uhlenbeck (60 dias de janela).
3. Calcular o **s-score** `(X − m)/σ_eq` e só operar ações com reversão rápida (meia-vida curta).
4. Abrir vendido com s > 1,25, comprado com s < −1,25; fechar perto de zero (os limites são os do artigo).
5. Hedgear com os fatores, de modo que a carteira fique neutra.

**Evidência:** Sharpe de cerca de 1,1 com ETFs em 1997–2007, com deterioração depois de 2002; 0,9 com PCA em 2003–2007; incorporar volume melhorou os sinais de ETF (1,51 em 2003–2007).[^al2010]

**Riscos:** decaimento (o próprio artigo mostra a queda depois de 2002), desalavancagem coletiva como em agosto de 2007, e alta sensibilidade a custos, porque o giro é diário.

[^al2010]: Avellaneda e Lee (2010), *Quantitative Finance* 10(7).

## Regras que usam este trade

<!-- regras:auto -->
* [Deflacione o Sharpe pelo número de tentativas](../regras/pesquisa-e-backtest/deflacione-o-sharpe-pelo-numero-de-tentativas.md) - O Sharpe do melhor de N backtests é inflado pela seleção. Compare-o com o Sharpe máximo esperado por acaso e corrija pela assimetria e curtose antes de alocar capital.
* [Espere metade do retorno publicado](../regras/pesquisa-e-backtest/espere-decaimento-pos-publicacao.md) - Retornos de anomalias publicadas caem cerca de um quarto fora da amostra original e mais da metade depois da publicação. Planeje com o número descontado.
* [Estratégias parecidas quebram juntas: limite alavancagem antes da crise](../regras/arbitragem-estatistica/estrategias-parecidas-quebram-juntas.md) - Em agosto de 2007, carteiras quant market-neutral perderam muito em poucos dias porque um grande fundo liquidou posições parecidas. Alavancagem e crowding transformam um risco pequeno em perda grande.
* [Exija t acima de 3 para um sinal novo](../regras/pesquisa-e-backtest/exija-t-acima-de-3.md) - Com centenas de fatores já testados, o corte usual t > 2 aceita muitos falsos positivos. Um fator novo deveria ter t acima de cerca de 3, e mesmo assim muitos publicados não replicam.
* [Neutralize mercado e setor antes de operar reversão](../regras/arbitragem-estatistica/neutralize-fatores-antes-de-reverter.md) - A reversão à média funciona no resíduo, não no preço bruto. Tire o mercado e os fatores setoriais de cada ação antes de calcular o sinal, e hedgeie com eles na carteira.
* [Os custos decidem a estratégia: giro alto precisa de muito sinal](../regras/execucao-e-risco/custos-decidem-a-estrategia.md) - Muitas anomalias somem depois de custos. Estratégias com giro mensal abaixo de 50% em geral sobrevivem; acima disso, poucas. Use faixas de manutenção para girar menos.
* [Pares exigem cointegração testada, stop e saída por tempo](../regras/arbitragem-estatistica/pares-exigem-cointegracao-e-stop.md) - Correlação alta não faz um par. Exija spread estacionário com meia-vida curta, e saia quando o spread passar de um limite ou não reverter em poucas meias-vidas: é assim que se perde em pares.
* [Use dados point-in-time e o universo histórico](../regras/pesquisa-e-backtest/use-dados-point-in-time.md) - O erro mais comum de backtest é usar informação que ainda não existia (look-ahead) ou só as empresas que sobreviveram. Use a data de publicação dos dados e a composição histórica do universo.
* [Valide sem vazamento temporal: walk-forward ou CV com purga](../regras/pesquisa-e-backtest/valide-sem-vazamento-temporal.md) - Em séries financeiras, o k-fold comum vaza informação porque os rótulos se sobrepõem no tempo. Use walk-forward ou validação cruzada com purga e embargo, e guarde um período intocado.
<!-- /regras:auto -->
