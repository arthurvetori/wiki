---
type: Concept
title: "Métodos numéricos segundo Hull: árvores, Monte Carlo e diferenças finitas"
description: "Árvores e diferenças finitas trabalham do fim para o começo e tratam americanas; Monte Carlo trabalha do começo para o fim e trata dependência de caminho e muitas variáveis. Extensões resolvem barreiras, caminho, várias variáveis e americanas em Monte Carlo."
tags: [metodos-numericos, arvores, monte-carlo, diferencas-finitas, longstaff-schwartz, barreiras]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Métodos numéricos segundo Hull: árvores, Monte Carlo e diferenças finitas

## Os três métodos (cap. 21)
| Método | Direção | Bom para | Limitações |
|---|---|---|---|
| **Árvores** binomial e trinomial | do fim para o começo | **americanas** | caminho e muitas variáveis |
| **Monte Carlo** | do começo para o fim | **caminho**, payoffs complexos, **muitas variáveis** (fica relativamente mais eficiente quanto mais variáveis) | lento; americanas exigem extensões |
| **Diferenças finitas** | do fim para o começo | americanas e europeias; o explícito equivale a uma árvore trinomial; o **implícito** converge sem cuidados especiais | 3+ variáveis ficam caras; caminho é difícil |

[^hull2022]

## Extensões (cap. 27)
- **Caminho em árvores:** guarde valores representativos da função do caminho (por exemplo, a média de uma asiática) em cada nó.
- **Barreiras em árvores:** convergem devagar. Ponha os nós **sobre** a barreira, interpole ou refine a malha perto dela.
- **Duas variáveis correlacionadas:** transforme-as em não correlacionadas, ajuste a posição dos nós ou ajuste as probabilidades.
- **Americanas em Monte Carlo:** **Longstaff-Schwartz** (regressão de mínimos quadrados para o valor de continuar) ou parametrização da fronteira de exercício.
- **Conversíveis:** árvore com ramos de default, a opção de conversão do investidor e a de call do emissor.

Comparações e implementações: [métodos numéricos](../../opcoes/modelos/metodos-numericos.md) na seção de opções.

[^hull2022]: Hull (2022), caps. 21 e 27.
