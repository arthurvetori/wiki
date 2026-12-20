---
type: Concept
title: "Hedge por fatores: PCA e durations de Nelson-Siegel"
description: "Para hedgear movimentos não paralelos, reduza a curva a poucos fatores (por PCA ou pelos parâmetros de Nelson-Siegel) e zere a sensibilidade da carteira a cada um, com tantos instrumentos de hedge quantos fatores."
tags: [hedge, pca, nelson-siegel, nivel, inclinacao, curvatura, fatores]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Hedge por fatores

**Princípio comum (cap. 6.2):** escreva a variação de cada taxa zero como função de poucos fatores e calcule a **$duration da carteira em relação a cada fator**. Com `k` fatores, use `k` instrumentos de hedge e resolva um sistema linear para zerar todas as exposições.[^martellini2003]

## Duas formas de achar os fatores
| | PCA | Modelo de curva (Nelson-Siegel, Svensson) |
|---|---|---|
| Como | componentes principais das **variações históricas** das taxas zero | sensibilidade do preço a cada **parâmetro** (β₀ nível, β₁ inclinação, β₂ curvatura) |
| Prós | fatores ortogonais, estimados dos dados; 3 fatores explicam a maior parte da variância | interpretação direta; não depende da janela histórica |
| Contras | os loadings mudam com a amostra; difícil de comunicar | os fatores não são ortogonais; depende da boa especificação do modelo |
| Nome das sensibilidades | "$durations de componente principal" | "$durations de nível, inclinação e curvatura" |

## Exemplo do livro (cap. 8)
Um gestor com uma carteira em escada quer se proteger de **inclinação**, mas manter a aposta em **nível**. Ele vende um título de 5 anos na quantidade que zera a $duration em relação a β₁. A carteira fica imune a movimentos de inclinação e ainda ganha se β₀ cair.[^martellini2003]

## Relação com outras páginas
- Os fatores são os de Litterman e Scheinkman. Veja [nível, inclinação e curvatura](../../macro-trading/conceitos/nivel-inclinacao-curvatura.md).
- Na prática de mesa, os mesmos fatores definem os pesos de steepeners e butterflies. Veja [Pese trades de curva por beta](../../macro-trading/regras/curva/pese-curva-por-beta.md).

## Implementação
```python
from renda_fixa import pca_curve, ns_factor_durations
var_explicada, loadings = pca_curve(variacoes_diarias)       # linhas = datas, colunas = vértices
ns_factor_durations(0.05, 10, (0.05, -0.02, 0.01, 2.0))      # $durations em relação a β0, β1, β2
```
O teste de PCA usa dados simulados com nível e inclinação e confirma que o 1º fator tem todos os loadings positivos e explica mais de 85% da variância. Código em [`renda_fixa.py`](../codigo/renda_fixa.py).

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), caps. 3, 6 e 8.
