---
type: Source
title: "Decomposing Real and Nominal Yield Curves (Abrahams, Adrian, Crump, Moench & Yu, 2016)"
description: "Modelo afim conjunto de Treasuries e TIPS que separa o yield nominal em juro real esperado, inflação esperada, prêmio real, prêmio de risco de inflação e liquidez."
resource: https://www.newyorkfed.org/research/staff_reports/sr570.pdf
tags: [artigo, term-premium, premio-risco-inflacao, tips, breakeven, liquidez]
author: [Michael Abrahams, Tobias Adrian, Richard K. Crump, Emanuel Moench, Rui Yu]
publisher: Journal of Monetary Economics (FRBNY Staff Report 570)
year: 2016
x-wiki-citation: "Abrahams, M., Adrian, T., Crump, R. K., Moench, E. & Yu, R. (2016). Decomposing Real and Nominal Yield Curves. Journal of Monetary Economics, 84, 182-200."
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Abrahams et al. (2016): decompondo curvas real e nominal

**Ideia central:** um modelo afim estimado com seis componentes principais de Treasuries e TIPS, mais um **fator de liquidez**. Ele divide os yields em cinco partes:

`yield nominal = juro real curto esperado + inflação esperada + prêmio real + prêmio de risco de inflação + liquidez`

**Resultados:**
- A variação do prêmio de prazo **nominal** dos EUA vem sobretudo do prêmio **real**.
- Os anúncios de compras de títulos do Fed (LSAP) derrubaram os yields principalmente pela queda do **prêmio real**.
- No Reino Unido, o prêmio de risco de inflação **caiu muito** quando o Banco da Inglaterra adotou meta de inflação.
- Breakevens ajustados por liquidez e por prêmio de inflação preveem a inflação **bem melhor** que os breakevens brutos.

**Onde aparece na wiki:**
- [Prêmio de risco de inflação](../conceitos/premio-risco-inflacao.md)
- Complementa as regras de [linkers](../regras/linkers/index.md) do livro de Willer.
