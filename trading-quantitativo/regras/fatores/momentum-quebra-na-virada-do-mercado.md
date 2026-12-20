---
type: Trading Rule
title: "Momentum quebra na virada do mercado: reduza depois de quedas fortes"
description: "Os grandes crashes do momentum acontecem quando o mercado se recupera após um bear market: os perdedores vendidos disparam. Reduza a exposição quando a volatilidade é alta e o mercado acabou de cair."
tags: [momentum, crash, volatilidade, risco-de-cauda]
x-wiki-asset-class: [quant-acoes]
x-wiki-trade-types: [momentum-cross-section, vol-targeting]
sources:
  - id: fatores
    resource: ../../fontes/fatores-e-anomalias.md
    title: "Referências de fatores e anomalias"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Momentum quebra na virada do mercado: reduza depois de quedas fortes

> **Regra:**
> 1. Depois de um bear market e com volatilidade alta, **reduza** o momentum.
> 2. Escale a posição pelo inverso da volatilidade do próprio momentum.
> 3. Monitore o beta da perna vendida: depois de quedas, ela fica cheia de ações de beta alto.

## Por que funciona
Depois de uma queda forte, os perdedores do último ano são as ações de beta alto. O momentum fica vendido em beta. Quando o mercado volta, essas ações sobem muito mais, como uma opção de compra vendida.

## Evidência
- Daniel e Moskowitz (2016): os crashes são raros, fortes e em parte previsíveis; em março a maio de 2009, o decil perdedor subiu 163% e o vencedor, 8%. Uma estratégia dinâmica que reduz o peso nesses estados quase dobra o Sharpe.[^dm2016]
- Barroso e Santa-Clara (2015): escalar pela volatilidade realizada do momentum praticamente elimina os crashes.[^bsc2015]

## Ressalvas
A redução custa retorno em recuperações que não viram crash. A regra reduz a cauda, não a elimina.

[^dm2016]: Daniel e Moskowitz (2016), *Journal of Financial Economics* 122(2).
[^bsc2015]: Barroso e Santa-Clara (2015), *Journal of Financial Economics* 116(1).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Momentum cross-section (vencedores menos perdedores)](../../trades/momentum-cross-section.md), [Vol targeting (gestão pela volatilidade)](../../trades/vol-targeting.md)
<!-- /trades:auto -->
