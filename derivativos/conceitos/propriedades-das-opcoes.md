---
type: Concept
title: "Propriedades das opções: fatores, limites e paridade"
description: "Seis fatores determinam o preço de uma opção sobre ação. Sem nenhuma hipótese de volatilidade já se obtêm limites de não arbitragem e a paridade put-call das europeias."
tags: [opcoes, limites, paridade-put-call, exercicio-antecipado, fatores]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Propriedades das opções: fatores, limites e paridade

## Os seis fatores (cap. 11)
| Fator ↑ | Call europeia | Put europeia | Call americana | Put americana |
|---|---|---|---|---|
| Preço da ação | + | − | + | − |
| Strike | − | + | − | + |
| Prazo | ? | ? | + | + |
| Volatilidade | + | + | + | + |
| Juro livre de risco | + | − | + | − |
| Dividendos | − | + | − | + |

## Limites sem modelo
- Call: `max(S₀ − K·e^(−rT), 0) ≤ c ≤ S₀`. Put: `max(K·e^(−rT) − S₀, 0) ≤ p ≤ K·e^(−rT)`.
- Com dividendos de VP `D`: troque `S₀` por `S₀ − D`.
- **Paridade put-call (europeias):** `c + K·e^(−rT) = p + S₀` (com dividendos, `S₀ − D`). Para americanas, só há limites para `C − P`.[^hull2022]
- Uma call americana sem dividendos **nunca** deve ser exercida antes: vale o mesmo que a europeia. Com dividendos, pode valer a pena exercer logo antes da última data ex.

Veja [paridade e sintéticos](../../opcoes/conceitos/paridade-put-call.md) e [exercício antecipado](../../opcoes/conceitos/exercicio-antecipado.md) na seção de opções.

## Estratégias (cap. 12)
Notas com principal protegido (zero-cupom + call), venda coberta, put protetora, spreads (bull, bear, butterfly, calendar, diagonal) e combinações (straddle, **strip** = 1 call + 2 puts, **strap** = 2 calls + 1 put, strangle). As páginas detalhadas estão em [tipos de trade de opções](../../opcoes/trades/index.md).

[^hull2022]: Hull (2022), caps. 10–12.
