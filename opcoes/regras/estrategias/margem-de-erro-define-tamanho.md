---
type: Trading Rule
title: "A margem de erro define o tamanho da posição"
description: "Entre spreads com edge parecido, escolha o que aguenta mais erro de preço e de vol. Straddles e strangles são os que têm menos margem. Posição pequena se a margem é pequena; grande só se a margem é grande."
tags: [risco, margem-de-erro, tamanho, straddle, ratio-spread]
x-wiki-asset-class: [opcoes-geral]
x-wiki-trade-types: [straddle, strangle, ratio-spread, butterfly]
x-wiki-book-section: "13"
sources:
  - id: natenberg2015
    resource: ../../fontes/natenberg-2015-option-volatility-pricing.md
    title: "Natenberg (2015), cap. 13"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# A margem de erro define o tamanho da posição

> **Regra:**
> 1. Para cada spread candidato, pergunte: **quanto a vol pode errar** (em pontos) antes de o edge sumir? E **quanto o preço pode andar** antes de virar prejuízo?
> 2. Entre spreads com edge parecido, prefira o de **maior margem de erro**.
> 3. **Dimensione pela margem:** se sua vol é 25% e o melhor spread só dá lucro com a implícita até 23% (2 pontos de margem), opere pequeno. Se dá até 18% (7 pontos) e essa vol é raríssima, opere grande.

## Evidência (Natenberg, cap. 13)
- Entre um straddle vendido e um ratio spread com edge parecido, o **ratio spread** tolera erros muito maiores de preço (gamma) e de vol (vega). É a escolha clara.
- Os traders aprendem rápido que straddles e strangles são os spreads **mais arriscados**, comprados ou vendidos. Comprar não é seguro só porque o risco é limitado: perder um pouco todo dia, com o mercado parado, também machuca.[^natenberg2015]

## Por que funciona
A sua previsão de vol tem erro. Um bom spread não é o que ganha mais quando tudo dá certo, mas o que perde menos quando dá errado.

## Ressalvas
- Liquidez importa: o melhor spread no papel pode ser caro de executar. Natenberg alerta que o mercado mais perigoso é aquele em que **nem as opções nem o ativo** são líquidos.
- Nenhum spread passa em todos os testes de risco. Se passasse, não teria edge.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Straddle](../../trades/straddle.md), [Strangle](../../trades/strangle.md), [Ratio spread e backspread](../../trades/ratio-spread.md), [Butterfly (opções)](../../trades/butterfly.md)
<!-- /trades:auto -->

[^natenberg2015]: Natenberg (2015), cap. 13.
