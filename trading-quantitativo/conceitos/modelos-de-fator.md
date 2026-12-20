---
type: Concept
title: "Modelos de fator: CAPM, Fama-French e Carhart"
description: "Como os retornos são decompostos em exposições a fatores (mercado, tamanho, valor, momentum, lucratividade, investimento) e como isso separa alfa de prêmio conhecido."
tags: [fatores, fama-french, carhart, capm, alfa, beta]
x-wiki-asset-class: [quant-acoes]
sources:
  - id: fatores
    resource: ../fontes/fatores-e-anomalias.md
    title: "Referências de fatores e anomalias"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Modelos de fator: CAPM, Fama-French e Carhart

## A ideia
`r_i − r_f = α_i + Σ_k β_ik·F_k + ε_i`. Os fatores F são carteiras long-short (por exemplo, compradas em ações baratas e vendidas em caras). Se uma estratégia tem α ≈ 0 depois de controlar pelos fatores, ela é só uma reembalagem de prêmios conhecidos, que podem ser comprados mais barato.

## Os modelos clássicos
| Modelo | Fatores | Referência |
|---|---|---|
| CAPM | mercado | Sharpe (1964), Lintner (1965) |
| Fama-French 3 | mercado, tamanho (SMB), valor (HML) | Fama e French (1993)[^ff1993] |
| Carhart 4 | + momentum (UMD) | Carhart (1997)[^carhart] |
| Fama-French 5 | + lucratividade (RMW), investimento (CMA) | Fama e French (2015)[^ff2015] |

## Usos em trading quantitativo
- **Atribuição:** quanto do retorno veio de cada fator e quanto é alfa.
- **Neutralização:** tirar a exposição a mercado, setor ou fatores indesejados para isolar o sinal (é o que faz a [stat arb por resíduos](../trades/stat-arb-residual.md)).
- **Risco:** modelos comerciais (Barra, Axioma) estimam a covariância pelos fatores, o que é mais estável que a matriz amostral com milhares de ações.

## Debate
Prêmio de risco ou erro de apreçamento? Para valor, a explicação de risco (empresas em dificuldade) concorre com a comportamental (extrapolação). A distinção importa: um prêmio de risco deve persistir; um erro de apreçamento pode sumir quando é publicado ([decaimento](../regras/pesquisa-e-backtest/espere-decaimento-pos-publicacao.md)).

[^ff1993]: Fama e French (1993), *Journal of Financial Economics* 33(1).
[^carhart]: Carhart (1997), *Journal of Finance* 52(1).
[^ff2015]: Fama e French (2015), *Journal of Financial Economics* 116(1).
