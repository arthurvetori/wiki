---
type: Trade Type
title: "Valor relativo rich/cheap (contra a curva ajustada)"
description: "Compara a yield de cada título com a yield teórica de uma curva zero ajustada a títulos parecidos; o desvio padronizado (z-score) sinaliza títulos caros para vender e baratos para comprar."
tags: [valor-relativo, rich-cheap, z-score, curva-ajustada, strips]
x-wiki-asset-class: [renda-fixa]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Valor relativo rich/cheap (contra a curva ajustada)

**Duas abordagens (cap. 8.2.1):**
1. **Arbitragem de strips:** um título e a soma dos strips que o reconstituem têm os mesmos fluxos. Se os preços diferem, há arbitragem sem risco. Na prática, as diferenças são pequenas e somem rápido.
2. **Rich/cheap estatístico:** compare a yield de mercado com a yield teórica da [curva ajustada](../conceitos/curva-zero.md) e acompanhe o desvio ao longo do tempo.

**Os cinco passos do livro:**
1. Ajuste uma curva zero com ativos homogêneos (mesmo emissor, rating ou setor, e liquidez).
2. Calcule o preço e a yield teóricos de cada título. O spread (mercado − teórico) mostra se está barato (positivo) ou caro (negativo).
3. Faça a análise de **z-score** do spread numa janela de 30, 60 ou 90 dias úteis.
4. Abra posições compradas no barato e vendidas no caro, **$duration-neutras**.
5. Desmonte por um critério definido **antes**.[^martellini2003]

Veja a regra [Rich/cheap: z-score com cuidado de liquidez](../regras/gestao-ativa/rich-cheap-com-z-score.md).

## Regras que usam este trade

<!-- regras:auto -->
* [Analise corporates contra a curva de swap, não contra Treasuries](../regras/credito/analise-corporates-contra-swap.md) - O spread sobre swap isola o prêmio de crédito específico do emissor e evita o erro de modelo de escolher uma curva soberana. Use-o para rich/cheap entre corporates.
* [Para análise e risco, prefira curvas ajustadas (Nelson-Siegel, splines) ao bootstrapping](../regras/risco/prefira-metodos-indiretos-de-curva.md) - O bootstrapping é exato mas propaga ruído de preço e gera forwards serrilhadas. Ajustes indiretos com poucos parâmetros são mais estáveis e têm fatores interpretáveis; escolha bem a cesta de títulos.
* [Rich/cheap: z-score contra a curva ajustada, com cuidado de liquidez](../regras/gestao-ativa/rich-cheap-com-z-score.md) - Títulos com yield anormal em relação à curva ajustada de títulos parecidos tendem a voltar. Use o z-score do desvio, neutralize a duration (e a inclinação) e descarte desvios explicados por liquidez, CTD ou efeito benchmark.
<!-- /regras:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003).
