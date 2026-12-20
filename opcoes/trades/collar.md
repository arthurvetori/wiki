---
type: Trade Type
title: "Collar e seagull"
description: "Collar: ativo mais put comprada mais call vendida, uma proteção barata com teto de ganho. Seagull: collar com uma terceira opção vendida para baratear ainda mais, ao custo de uma proteção incompleta."
tags: [collar, seagull, hedge, estruturados, fx]
x-wiki-asset-class: [opcoes-geral, opcoes-fx]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
  - id: wystup2006
    resource: ../fontes/wystup-2006-fx-options-structured-products.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Collar e seagull

**Collar (Natenberg, cap. 17):** posição comprada no ativo + put comprada (piso) + call vendida (teto). Com custo zero, a call financia a put. Em FX corporativo, é o "range forward" (Wystup 2.1.8).

**Seagull (Wystup 1.4.7):** por exemplo, para quem precisa comprar USD: +call de USD, −put de USD e −call de USD num strike mais alto. A segunda call vendida reduz o custo, mas a proteção **acaba** acima desse strike.

**Trade-offs:**
| Estrutura | Custo | Proteção | Ganho |
|---|---|---|---|
| Put comprada | prêmio cheio | total abaixo do strike | ilimitado |
| Collar | ~zero | total abaixo do piso | limitado ao teto |
| Seagull | ~zero ou crédito | só entre dois strikes | limitado |

**Skew importa:** com skew negativo (puts caras), o collar de custo zero tem um teto **baixo**. Com skew positivo, o contrário.

## Regras que usam este trade

<!-- regras:auto -->
* (nenhuma regra ainda)
<!-- /regras:auto -->
