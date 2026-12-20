---
type: Concept
title: "Forwards e futuros: preço por custo de carregamento"
description: "O preço forward de um ativo de investimento sai de arbitragem: spot capitalizado pelo custo de carregamento. Em ativos de consumo entra o convenience yield. Futuros diferem dos forwards pelo ajuste diário e pela câmara."
tags: [forward, futuros, cost-of-carry, convenience-yield, margem, ccp]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Forwards e futuros: preço por custo de carregamento

## Forward contra futuro (caps. 1–2)
| | Forward | Futuro |
|---|---|---|
| Onde | balcão, contrato privado | bolsa, padronizado |
| Liquidação | no vencimento | **ajuste diário** (margem de variação) |
| Risco de crédito | bilateral (exige colateral ou CVA) | câmara/CCP com margens |
| Entrega | em geral uma data | janela de entrega, opções para o vendedor |

Para a maioria dos fins, os preços forward e futuro são **iguais**. Eles coincidem exatamente com juros determinísticos (cap. 5).[^hull2022]

## Preço por arbitragem (cap. 5)
| Ativo de investimento | Preço forward `F₀` |
|---|---|
| sem renda | `S₀·e^(rT)` |
| renda conhecida de VP `I` | `(S₀ − I)·e^(rT)` |
| yield conhecido `q` (índice, moeda: `q` = juro externo) | `S₀·e^((r−q)T)` |
| com custo de estocagem `U` | `(S₀ + U)·e^(rT)` |

- **Valor** de um forward comprado com preço `K`: `(F₀ − K)·e^(−rT)`.
- **Custo de carregamento** = estocagem + financiamento − renda. O forward supera o spot pelo custo de carregamento.
- **Ativos de consumo** (petróleo, grãos): só existe um **limite superior** por arbitragem. O **convenience yield** (o benefício de ter o físico) explica forwards abaixo do custo de carregamento.
- **Forward contra spot esperado (CAPM):** se o ativo tem correlação positiva com o mercado, o futuro fica **abaixo** do spot esperado (o comprador recebe um prêmio de risco).

## Margens e CCP
Os futuros têm margem inicial e de manutenção, e as perdas e ganhos são liquidados diariamente. No balcão, desde a crise, os derivativos padrão entre instituições financeiras passam por **CCPs** com margem inicial e de variação. Os não compensados exigem margem bilateral. Esse é o pano de fundo do [MVA](../xva/mva.md).

## Implementação
```python
from derivativos import forward_price, forward_value
forward_price(S0=100, r=0.05, T=1, q=0.02)        # índice ou moeda
forward_value(F0=105, K=100, r=0.05, T=2)
```
Código em [`derivativos.py`](../codigo/derivativos.py).

[^hull2022]: Hull (2022), caps. 1, 2 e 5.
