# Pesquisa, backtest e overfitting

* [Deflacione o Sharpe pelo número de tentativas](deflacione-o-sharpe-pelo-numero-de-tentativas.md) - O Sharpe do melhor de N backtests é inflado pela seleção. Compare-o com o Sharpe máximo esperado por acaso e corrija pela assimetria e curtose antes de alocar capital.
* [Espere metade do retorno publicado](espere-decaimento-pos-publicacao.md) - Retornos de anomalias publicadas caem cerca de um quarto fora da amostra original e mais da metade depois da publicação. Planeje com o número descontado.
* [Exija t acima de 3 para um sinal novo](exija-t-acima-de-3.md) - Com centenas de fatores já testados, o corte usual t > 2 aceita muitos falsos positivos. Um fator novo deveria ter t acima de cerca de 3, e mesmo assim muitos publicados não replicam.
* [Use dados point-in-time e o universo histórico](use-dados-point-in-time.md) - O erro mais comum de backtest é usar informação que ainda não existia (look-ahead) ou só as empresas que sobreviveram. Use a data de publicação dos dados e a composição histórica do universo.
* [Valide sem vazamento temporal: walk-forward ou CV com purga](valide-sem-vazamento-temporal.md) - Em séries financeiras, o k-fold comum vaza informação porque os rótulos se sobrepõem no tempo. Use walk-forward ou validação cruzada com purga e embargo, e guarde um período intocado.
