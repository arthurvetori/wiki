---
type: Concept
title: "Prêmio de risco de inflação"
description: "A parte do yield nominal (e do breakeven) que paga pela incerteza sobre a inflação futura. Separá-la da inflação esperada e da liquidez muda a leitura dos breakevens."
tags: [premio-risco-inflacao, breakeven, linkers, term-premium, liquidez]
sources:
  - id: abrahams2016
    resource: ../fontes/abrahams-et-al-2016-real-nominal.md
  - id: wright2011
    resource: ../fontes/wright-2011-incerteza-inflacao.md
  - id: kimwright2005
    resource: ../fontes/kim-wright-2005-modelo-tres-fatores.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Prêmio de risco de inflação

**Definição:** o retorno extra que quem compra um título **nominal** exige por carregar o risco de a inflação vir diferente do esperado. Com títulos indexados (TIPS, NTN-B, linkers), o yield nominal se divide assim:[^abrahams2016]

| Componente | Aparece em |
|---|---|
| Juro real curto esperado | nominal e indexado |
| Prêmio de prazo **real** | nominal e indexado |
| Inflação esperada | só nominal |
| **Prêmio de risco de inflação** | só nominal |
| Liquidez (o indexado costuma ser menos líquido) | sobretudo indexado |

**Breakeven = inflação esperada + prêmio de risco de inflação − efeito de liquidez.** O breakeven bruto **não** é a expectativa de inflação.

## O que dizem os estudos
- Nos EUA, a variação do prêmio nominal vem **sobretudo do prêmio real**, não do prêmio de inflação.[^abrahams2016]
- Kim e Wright atribuem cerca de dois terços da queda do prêmio nominal nos anos 2000 ao prêmio real.[^kimwright2005]
- **Credibilidade importa:** no Reino Unido, o prêmio de inflação despencou com a adoção da meta de inflação.[^abrahams2016] Em 10 países, o prêmio de prazo caiu mais onde a incerteza de inflação caiu.[^wright2011]
- Breakevens ajustados por prêmio e liquidez preveem a inflação muito melhor que os brutos.

## Uso em trading
- Antes de dizer que o breakeven está "caro", estime quanto dele é prêmio e liquidez. Isso complementa a regra do livro de [valuation de breakeven](../regras/linkers/valuation-breakeven.md).
- Choques de **credibilidade** (do BC ou fiscais) aumentam o prêmio de inflação e tendem a produzir **bear steepening**. Veja [regimes da curva](regimes-da-curva.md) e [Credibilidade e incerteza de inflação definem o nível do prêmio](../regras/curva/incerteza-inflacao-eleva-term-premium.md).
- Em EM, a liquidez dos linkers é bem menor. O componente de liquidez pode ser grande e instável.

[^abrahams2016]: Abrahams, Adrian, Crump, Moench & Yu (2016), *Journal of Monetary Economics* 84.
[^wright2011]: Wright (2011), *American Economic Review* 101(4).
[^kimwright2005]: Kim & Wright (2005), FEDS 2005-33.
