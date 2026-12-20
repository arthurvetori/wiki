---
type: Concept
title: "KVA (capital valuation adjustment)"
description: "KVA cobra de uma operação o custo do capital regulatório incremental (risco de contraparte via SA-CCR, risco de CVA, risco de mercado e operacional) ao longo da vida, a uma taxa de retorno exigida. A teoria (Modigliani-Miller) diz que o custo marginal do capital é baixo."
tags: [kva, capital, sa-ccr, ba-cva, sa-cva, modigliani-miller, hurdle-rate]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
  - id: xva-refs
    resource: ../fontes/referencias-xva-e-regulacao.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# KVA (capital valuation adjustment)

## Definição (cap. 9.3)
Se uma operação exige que o banco mantenha capital próprio extra durante a sua vida, o **KVA** é o custo disso:

`KVA ≈ Σ h·E[K(t)]·D(t)·S(t)·Δt`

- `E[K(t)]` é o capital incremental **esperado** em cada data. Tem componentes de risco de **crédito de contraparte**, de **CVA**, de **mercado** e **operacional**, estimados separadamente.
- `h` é a taxa de retorno exigida sobre o capital (o "hurdle", por exemplo, 15%).[^hull2022]

## Como se calcula o capital (contexto regulatório)
- **Risco de contraparte:** **SA-CCR**, com `EAD = α·(RC + PFE)` e **α = 1,4** (RC = custo de reposição; PFE = add-on por classe de ativo, com reconhecimento de colateral e netting). Ou modelos internos (IMM).
- **Risco de CVA:** **BA-CVA** ou **SA-CVA** (Basileia III).
- **Risco de mercado:** FRTB.
- Na prática, às vezes é preciso modelar a **carteira inteira** do banco para achar o efeito incremental. Por isso o KVA é o mais complexo dos XVAs.

## O debate
| Praticante | Economista financeiro |
|---|---|
| "os acionistas exigem 15%; uma operação que consome capital tem de render 15% sobre ele" | um banco mais financiado por capital fica **menos arriscado**, e tanto o retorno exigido pelos acionistas quanto o pelos credores **caem** |
| usa o custo **médio** do capital como barreira | o custo **marginal** do capital novo é baixo (Modigliani-Miller, 1958 e 1963; o argumento tem mais de 50 anos) |
| — | o mesmo erro de usar o WACC para todos os projetos: favorece o arriscado e penaliza o seguro |

O livro encerra com o praticante respondendo que não tem certeza de que é assim que as coisas funcionam na prática. O KVA é amplamente usado na precificação, mesmo sem consenso teórico. Veja [O KVA e o debate de Modigliani-Miller](../regras/xva/kva-e-o-debate-modigliani-miller.md).

## Implementação
```python
from derivativos import sa_ccr_ead, kva
sa_ccr_ead(replacement_cost=10, pfe_addon=5)               # 21 (α = 1,4)
kva(expected_capital=[8]*4, times=[0.5, 1, 1.5, 2], hurdle=0.10, r=0.03)
```
Código em [`derivativos.py`](../codigo/derivativos.py). As regras de capital são muito mais detalhadas que esta aproximação: veja as [referências](../fontes/referencias-xva-e-regulacao.md).

[^hull2022]: Hull (2022), seções 9.3 e 9.4.
