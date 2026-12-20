---
type: Trading Rule
title: "Valide sem vazamento temporal: walk-forward ou CV com purga"
description: "Em séries financeiras, o k-fold comum vaza informação porque os rótulos se sobrepõem no tempo. Use walk-forward ou validação cruzada com purga e embargo, e guarde um período intocado."
tags: [validacao, machine-learning, purga, walk-forward]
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
# Valide sem vazamento temporal: walk-forward ou CV com purga

> **Regra:**
> 1. Nunca embaralhe observações no tempo para validar.
> 2. Retire do treino as observações cujos rótulos se sobrepõem ao teste (**purga**) e uma faixa logo depois do teste (**embargo**).
> 3. Guarde um período final fora da amostra e use-o **uma vez**.

## Por que funciona
Um rótulo de retorno de 20 dias em t compartilha 19 dias com o de t+1. Se um está no treino e o outro no teste, o modelo "vê" o teste. Purga e embargo cortam esse vazamento.[^ldp2018]

## Evidência
López de Prado (2018), cap. 7, mostra que o k-fold comum superestima o desempenho de classificadores financeiros; a validação combinatória com purga (CPCV) gera muitos caminhos de backtest em vez de um.

## Ressalvas
Walk-forward é mais simples e próximo do uso real, mas testa um único caminho histórico. Veja [validação](../../conceitos/validacao-walk-forward-e-cv-purgada.md).

[^ldp2018]: López de Prado (2018), *Advances in Financial Machine Learning*, cap. 7 e 12.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Momentum cross-section (vencedores menos perdedores)](../../trades/momentum-cross-section.md), [Trend following (time-series momentum)](../../trades/trend-following.md), [Valor (barato menos caro)](../../trades/valor.md), [Carry multiativos](../../trades/carry-multiativos.md), [Baixo risco (betting against beta)](../../trades/baixo-risco.md), [Qualidade (quality minus junk)](../../trades/qualidade.md), [Carteira multifator (valor + momentum + carry + qualidade)](../../trades/multifator.md), [Pairs trading](../../trades/pares.md), [Arbitragem estatística por resíduos (PCA ou ETFs)](../../trades/stat-arb-residual.md), [Reversão de curto prazo](../../trades/reversao-curto-prazo.md), [Drift pós-resultado (PEAD)](../../trades/pead.md)
<!-- /trades:auto -->
