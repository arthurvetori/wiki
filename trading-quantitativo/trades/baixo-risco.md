---
type: Trade Type
title: "Baixo risco (betting against beta)"
description: "Comprar ativos de beta baixo, alavancados até beta 1, e vender os de beta alto, desalavancados. Explora a preferência de investidores sem acesso a alavancagem por ativos arriscados."
tags: [baixo-risco, bab, beta, baixa-volatilidade, fatores]
x-wiki-asset-class: [quant-acoes, quant-multiativos]
sources:
  - id: fatores
    resource: ../fontes/fatores-e-anomalias.md
    title: "Referências de fatores e anomalias"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Baixo risco (betting against beta)

**Montagem (BAB):** ordenar por beta; perna comprada em baixo beta escalada para beta 1, perna vendida em alto beta escalada para beta 1; o fator fica neutro ao mercado.[^fp2014]

**Evidência:** Frazzini e Pedersen (2014) acham alfa positivo do BAB em ações americanas e internacionais, títulos do Tesouro, crédito e futuros. A linha de mercado de títulos é mais "achatada" do que o CAPM prevê.

**Por que existiria:** investidores que não podem ou não querem se alavancar (fundos mútuos, pessoas físicas) compram ativos de beta alto para ter mais retorno, encarecendo-os.

**Versões long-only:** ações de baixa volatilidade ou variância mínima, com o mesmo racional.

**Riscos:**
- Depende de **financiamento**: quando as condições apertam, o BAB perde (o próprio artigo prevê isso).
- Exposição a juros: ações de baixo beta (utilities, consumo básico) se comportam como títulos.
- Na implementação há debate sobre quanto do resultado vem da forma de calcular o beta e de pesos iguais em small caps.

[^fp2014]: Frazzini e Pedersen (2014), *Journal of Financial Economics* 111(1).

## Regras que usam este trade

<!-- regras:auto -->
* [Baixo risco depende de alavancagem barata](../regras/fatores/baixo-risco-depende-de-alavancagem.md) - O prêmio de baixo beta vem de quem não pode se alavancar. Para capturá-lo é preciso alavancar a perna de baixo beta, e a estratégia perde quando o financiamento aperta.
* [Deflacione o Sharpe pelo número de tentativas](../regras/pesquisa-e-backtest/deflacione-o-sharpe-pelo-numero-de-tentativas.md) - O Sharpe do melhor de N backtests é inflado pela seleção. Compare-o com o Sharpe máximo esperado por acaso e corrija pela assimetria e curtose antes de alocar capital.
* [Espere metade do retorno publicado](../regras/pesquisa-e-backtest/espere-decaimento-pos-publicacao.md) - Retornos de anomalias publicadas caem cerca de um quarto fora da amostra original e mais da metade depois da publicação. Planeje com o número descontado.
* [Exija t acima de 3 para um sinal novo](../regras/pesquisa-e-backtest/exija-t-acima-de-3.md) - Com centenas de fatores já testados, o corte usual t > 2 aceita muitos falsos positivos. Um fator novo deveria ter t acima de cerca de 3, e mesmo assim muitos publicados não replicam.
* [Use dados point-in-time e o universo histórico](../regras/pesquisa-e-backtest/use-dados-point-in-time.md) - O erro mais comum de backtest é usar informação que ainda não existia (look-ahead) ou só as empresas que sobreviveram. Use a data de publicação dos dados e a composição histórica do universo.
* [Valide sem vazamento temporal: walk-forward ou CV com purga](../regras/pesquisa-e-backtest/valide-sem-vazamento-temporal.md) - Em séries financeiras, o k-fold comum vaza informação porque os rótulos se sobrepõem no tempo. Use walk-forward ou validação cruzada com purga e embargo, e guarde um período intocado.
<!-- /regras:auto -->
