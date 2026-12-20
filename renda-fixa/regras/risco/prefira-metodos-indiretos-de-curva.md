---
type: Trading Rule
title: "Para análise e risco, prefira curvas ajustadas (Nelson-Siegel, splines) ao bootstrapping"
description: "O bootstrapping é exato mas propaga ruído de preço e gera forwards serrilhadas. Ajustes indiretos com poucos parâmetros são mais estáveis e têm fatores interpretáveis; escolha bem a cesta de títulos."
tags: [curva-zero, nelson-siegel, bootstrapping, splines, robustez]
x-wiki-asset-class: [renda-fixa]
x-wiki-trade-types: [rich-cheap]
x-wiki-book-section: "4"
sources:
  - id: martellini2003
    resource: ../../fontes/martellini-2003-fixed-income-securities.md
    title: "Martellini, Priaulet & Priaulet (2003), seção 4"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Para análise e risco, prefira curvas ajustadas (Nelson-Siegel, splines) ao bootstrapping

> **Regra:**
> - Para **apreçamento exato** de instrumentos líquidos (por exemplo, curva de swaps de mesa), o bootstrapping com interpolação cuidadosa serve.
> - Para **análise, rich/cheap e risco**, use um **ajuste indireto** (Nelson-Siegel-Svensson ou splines) sobre uma cesta **homogênea**.
> - Valide o ajuste numa cesta de **verificação** separada da de estimação.

## Por que funciona
- O método direto falta robustez: o erro de um preço contamina todos os prazos seguintes.[^martellini2003]
- Modelos paramétricos têm poucos parâmetros com significado (nível, inclinação, curvatura) e produzem forwards lisas.

## Ressalvas
- **Má especificação:** um modelo pobre demais força a curva e cria falsos sinais de rich/cheap.
- A otimização de Nelson-Siegel não é convexa. Use bons chutes iniciais e limites para `τ`.
- Títulos especiais (CTD, benchmarks, com opção) devem sair da cesta.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Valor relativo rich/cheap (contra a curva ajustada)](../../trades/rich-cheap.md)
<!-- /trades:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), seção 4.
