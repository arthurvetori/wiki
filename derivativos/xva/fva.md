---
type: Concept
title: "FVA (funding valuation adjustment): FCA, FBA e o debate"
description: "FVA ajusta o valor pelo custo de financiar posições não colateralizadas (FCA) menos o benefício quando elas geram caixa (FBA). O debate central é qual spread usar: o custo médio de captação do banco (prática) ou o custo marginal, quase livre de risco (teoria)."
tags: [fva, fca, fba, financiamento, colateral, hull-white, custo-marginal]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
  - id: xva-refs
    resource: ../fontes/referencias-xva-e-regulacao.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# FVA (funding valuation adjustment): FCA, FBA e o debate

## De onde vem (cap. 9.2)
No exemplo do livro, o Banco A faz um swap **sem colateral** com uma empresa e o hedgeia com um swap **compensado numa CCP** com o Banco B, que exige margem.
- Quando o swap com a empresa vale **positivo** para A, o hedge na CCP vale negativo: A posta margem de variação e não recebe nada da empresa. Precisa **captar**, e isso é um custo (**FCA**).
- No caso oposto, A recebe margem da CCP sem ter de postar para a empresa: isso é **fonte** de caixa (**FBA**).
- `FVA = FCA − FBA`. Uma opção comprada sem colateral gera custo de financiamento; uma vendida, benefício.[^hull2022]

**Fórmula usual:** `FCA ≈ Σ s_f·EE(t)·D(t)·S(t)·Δt` e `FBA ≈ Σ s_b·|ENE(t)|·D(t)·S(t)·Δt`, onde `s_f` é o spread de financiamento e `S(t)` as sobrevivências.

## O debate: qual spread?
| Prática de muitos bancos | Teoria (Hull-White, Andersen-Duffie-Song) |
|---|---|
| usa o **custo médio** de captação. No exemplo do livro: margem remunerada a fed funds − 20 bp, captação a fed funds + 100 bp ⇒ **120 bp** | a margem é um investimento de **baixíssimo risco** e deve render perto da taxa livre de risco. Com retorno exigido de fed funds + 10 bp, o custo é **30 bp** |
| "o caixa preso na margem não pode ser usado em outro lugar" | o spread de crédito da dívida tem a contrapartida do **DVA2** (o banco também pode dar default na dívida); não precisa ser repassado à mesa |
| — | projetos sem risco **reduzem** o custo médio de captação; usar o custo médio como barreira para tudo torna o banco **mais arriscado** com o tempo (como usar o WACC para todos os projetos) |
| — | Andersen-Duffie-Song: investir em margem transfere riqueza dos acionistas para os credores (o banco fica menos arriscado) |

Hull resume: os economistas trabalham com custo **marginal**, e muitos engenheiros financeiros, com custo **médio**. A parte do spread que é de **liquidez** (não de default) pode ser um custo legítimo. Veja [Use custo marginal, não médio](../regras/xva/fva-mva-custo-marginal-nao-medio.md).

## Outras questões
- **Sobreposição com DVA:** se o FBA usa o spread de crédito do próprio banco, ele pode contar duas vezes o benefício do DVA.
- **Nível de cálculo:** o FVA incremental pode ser calculado operação a operação, porque o financiamento líquido é a soma das operações (aproximadamente).

## Implementação
```python
from derivativos import fva
total, fca, fba = fva(ee, ene, times, funding_spread=0.003, r=0.03)   # spread marginal
```
O teste mostra que um spread marginal menor reduz o FVA. Código em [`derivativos.py`](../codigo/derivativos.py).

[^hull2022]: Hull (2022), seção 9.2.
