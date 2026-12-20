---
type: Trade Type
title: "Risk parity (paridade de risco)"
description: "Alocar entre classes de ativos de forma que cada uma contribua igualmente para o risco, e alavancar o conjunto até a volatilidade desejada. Alternativa à carteira 60/40, dominada pelo risco de ações."
tags: [risk-parity, alocacao, alavancagem, multiativos]
x-wiki-asset-class: [quant-multiativos]
sources:
  - id: fatores
    resource: ../fontes/fatores-e-anomalias.md
    title: "Referências de fatores e anomalias"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Risk parity (paridade de risco)

**Problema que resolve:** numa carteira 60/40, ações respondem por cerca de 90% do risco. A diversificação é aparente.

**Montagem:** pesos tais que `w_i·(Σw)_i` seja igual para todos; com correlações parecidas, `w_i ∝ 1/σ_i`. Títulos recebem peso alto. Alavancar até a volatilidade da carteira tradicional (por exemplo, 10%).[^mrt2010]

**Evidência e racional:** Asness, Frazzini e Pedersen (2012) argumentam que investidores avessos a alavancagem pagam caro por ativos arriscados (a mesma ideia do [BAB](baixo-risco.md)); carteiras de paridade de risco tiveram Sharpe maior que 60/40 na amostra deles.[^afp2012]

**Riscos:**
- **Correlação ações-títulos positiva:** em 2022 os dois caíram juntos com a alta de juros, e a estratégia teve perdas fortes.
- Custo e disponibilidade de alavancagem; dependência de décadas de juros em queda no backtest.
- Desalavancagem coletiva quando a volatilidade sobe (é uma forma de [vol targeting](vol-targeting.md)).

[^mrt2010]: Maillard, Roncalli e Teïletche (2010), *Journal of Portfolio Management* 36(4).
[^afp2012]: Asness, Frazzini e Pedersen (2012), *Financial Analysts Journal* 68(1).

## Regras que usam este trade

<!-- regras:auto -->
* [Baixo risco depende de alavancagem barata](../regras/fatores/baixo-risco-depende-de-alavancagem.md) - O prêmio de baixo beta vem de quem não pode se alavancar. Para capturá-lo é preciso alavancar a perna de baixo beta, e a estratégia perde quando o financiamento aperta.
* [Dimensione pela volatilidade prevista, com teto de alavancagem](../regras/execucao-e-risco/dimensione-pela-volatilidade.md) - A volatilidade é previsível e o retorno não. Escalar cada posição e a carteira pelo inverso da volatilidade recente mantém o risco estável e, em vários fatores, aumenta o Sharpe.
* [Use trend following como proteção em crises longas, não em quedas instantâneas](../regras/fatores/tendencia-protege-em-crises-longas.md) - Trend following historicamente ganhou nas grandes crises que duram meses, porque tem tempo de virar vendido. Em quedas de um dia (gap) não protege. Use como diversificador, não como seguro.
<!-- /regras:auto -->
