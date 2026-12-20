---
type: Concept
title: "Paridade put-call e sintéticos"
description: "Call menos put com o mesmo strike e vencimento é igual a um forward. Daí saem os sintéticos (call = put + ativo), as conversões e reversões, e as iron butterflies e iron condors."
tags: [paridade-put-call, sinteticos, conversao, reversao, arbitragem]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Paridade put-call e sintéticos

**Relação (europeias):** `C − P = e^(−rT)·(F − K) = S·e^(−qT) − K·e^(−rT)`

Vale para qualquer modelo, porque não depende da vol: é pura ausência de arbitragem. Por isso, **call e put com o mesmo strike e vencimento têm a mesma vol implícita** (nas europeias) e o mesmo gamma e vega.

## Sintéticos (Natenberg, cap. 14)
| Quero | Monto com |
|---|---|
| ativo comprado | call comprada + put vendida (mesmo K) |
| call comprada | put comprada + ativo comprado |
| put comprada | call comprada + ativo vendido |
| straddle | 2 calls + ativo vendido (ou 2 puts + ativo comprado), delta-ajustados |

- **Conversão:** ativo comprado + put comprada + call vendida (fica sem risco direcional). **Reversão:** o contrário. São as operações de arbitragem que mantêm a paridade.
- **Iron butterfly / iron condor:** a mesma exposição do butterfly ou condor tradicional, montada com puts embaixo e calls em cima. Veja [butterfly](../trades/butterfly.md) e [condor](../trades/condor.md).

## Por que importa
- Escolher a perna mais barata ou mais líquida para a mesma exposição.
- Detectar erros de dados: uma paridade "quebrada" indica forward, dividendo ou juro errado antes de indicar oportunidade.
- Em americanas, a paridade vira uma **desigualdade** por causa do exercício antecipado. Veja [exercício antecipado](exercicio-antecipado.md).

## Implementação
O teste `test_paridade_put_call` em [`test_opcoes.py`](../codigo/test_opcoes.py) verifica a relação no Black-Scholes, e `test_heston_limite_bs_e_paridade` faz o mesmo no Heston: a paridade vale em qualquer modelo.

[^natenberg2015]: Natenberg (2015), caps. 14 e 15.
