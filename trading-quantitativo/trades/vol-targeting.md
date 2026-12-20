---
type: Trade Type
title: "Vol targeting (gestão pela volatilidade)"
description: "Escalar a exposição de uma estratégia pelo inverso da volatilidade recente para manter o risco constante. Melhora o Sharpe de vários fatores e reduz os crashes do momentum."
tags: [vol-targeting, volatilidade, dimensionamento, momentum]
x-wiki-asset-class: [quant-acoes, quant-multiativos]
sources:
  - id: fatores
    resource: ../fontes/fatores-e-anomalias.md
    title: "Referências de fatores e anomalias"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Vol targeting (gestão pela volatilidade)

**Montagem:** exposição = `σ_alvo / σ̂`, com σ̂ estimada em 1–3 meses de retornos diários (ou EWMA) e um teto de alavancagem.

**Evidência:**
- Moreira e Muir (2017): carteiras de fatores escaladas pelo inverso da variância recente têm alfa positivo e Sharpe maior que as originais, porque a volatilidade sobe sem que o retorno esperado suba junto.[^mm2017]
- Barroso e Santa-Clara (2015): no momentum de ações, a escala pela volatilidade própria quase dobra o Sharpe e praticamente elimina os crashes de 1927–2011.[^bsc2015]

**Por que funciona:** a volatilidade é persistente e previsível; o retorno, não. Cortar posição quando a volatilidade sobe corta risco sem cortar retorno na mesma proporção.

**Riscos e críticas:**
- Ganho menor ou nulo em alguns fatores e fora da amostra (estudos posteriores acham resultados mistos).
- Vende depois da queda e compra depois da calma: em quedas instantâneas (gap), chega tarde.
- Muitos fundos fazendo o mesmo amplificam os movimentos ([crowding](../conceitos/decaimento-de-alfa-e-crowding.md)).

Implementação: `vol_target_weight` em [`quant.py`](../codigo/quant.py).

[^mm2017]: Moreira e Muir (2017), *Journal of Finance* 72(4).
[^bsc2015]: Barroso e Santa-Clara (2015), *Journal of Financial Economics* 116(1).

## Regras que usam este trade

<!-- regras:auto -->
* [Dimensione pela volatilidade prevista, com teto de alavancagem](../regras/execucao-e-risco/dimensione-pela-volatilidade.md) - A volatilidade é previsível e o retorno não. Escalar cada posição e a carteira pelo inverso da volatilidade recente mantém o risco estável e, em vários fatores, aumenta o Sharpe.
* [Momentum quebra na virada do mercado: reduza depois de quedas fortes](../regras/fatores/momentum-quebra-na-virada-do-mercado.md) - Os grandes crashes do momentum acontecem quando o mercado se recupera após um bear market: os perdedores vendidos disparam. Reduza a exposição quando a volatilidade é alta e o mercado acabou de cair.
<!-- /regras:auto -->
