---
type: Trading Rule
title: "Use dados point-in-time e o universo histórico"
description: "O erro mais comum de backtest é usar informação que ainda não existia (look-ahead) ou só as empresas que sobreviveram. Use a data de publicação dos dados e a composição histórica do universo."
tags: [look-ahead, survivorship, dados, backtest]
x-wiki-asset-class: [quant-acoes, quant-multiativos]
x-wiki-trade-types: [momentum-cross-section, trend-following, valor, carry-multiativos, baixo-risco, qualidade, multifator, pares, stat-arb-residual, reversao-curto-prazo, pead]
sources:
  - id: metodo
    resource: ../../fontes/metodologia-de-backtest-e-execucao.md
    title: "Referências de metodologia de backtest"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Use dados point-in-time e o universo histórico

> **Regra:**
> 1. Use a **data em que o dado ficou disponível**, não a data de referência (balanços saem semanas depois do trimestre; dados macro são revisados).
> 2. Inclua as empresas **deslistadas** e o retorno de deslistagem; use a composição do índice **na época**.
> 3. Execute no preço **seguinte** ao sinal, nunca no preço que gerou o sinal.

## Por que funciona
Esses vieses sempre vão na mesma direção: tornam o backtest melhor. Sobrevivência elimina as falências da perna comprada; look-ahead deixa a estratégia "saber" o resultado antes de todo mundo.

## Evidência
Os vieses e as correções estão descritos em [vieses de backtest](../../conceitos/vieses-de-backtest.md). López de Prado (2018) trata o backtest como ferramenta para **descartar** ideias, não para descobrir.[^ldp2018]

## Ressalvas
Dados point-in-time são caros. Na falta deles, use defasagens conservadoras (por exemplo, 4 a 6 meses para dados contábeis anuais, como faz a construção do HML de Fama-French).

[^ldp2018]: López de Prado (2018), *Advances in Financial Machine Learning*, cap. 11.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Momentum cross-section (vencedores menos perdedores)](../../trades/momentum-cross-section.md), [Trend following (time-series momentum)](../../trades/trend-following.md), [Valor (barato menos caro)](../../trades/valor.md), [Carry multiativos](../../trades/carry-multiativos.md), [Baixo risco (betting against beta)](../../trades/baixo-risco.md), [Qualidade (quality minus junk)](../../trades/qualidade.md), [Carteira multifator (valor + momentum + carry + qualidade)](../../trades/multifator.md), [Pairs trading](../../trades/pares.md), [Arbitragem estatística por resíduos (PCA ou ETFs)](../../trades/stat-arb-residual.md), [Reversão de curto prazo](../../trades/reversao-curto-prazo.md), [Drift pós-resultado (PEAD)](../../trades/pead.md)
<!-- /trades:auto -->
