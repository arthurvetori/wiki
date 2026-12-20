---
type: Trading Rule
title: "Deflacione o Sharpe pelo número de tentativas"
description: "O Sharpe do melhor de N backtests é inflado pela seleção. Compare-o com o Sharpe máximo esperado por acaso e corrija pela assimetria e curtose antes de alocar capital."
tags: [deflated-sharpe, overfitting, selecao, backtest]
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
# Deflacione o Sharpe pelo número de tentativas

> **Regra:**
> 1. Registre **quantas configurações** foram testadas (N) e a dispersão dos Sharpes delas.
> 2. Calcule o Sharpe máximo esperado só por sorte, SR₀, e o **Sharpe deflacionado** (DSR = probabilidade de o Sharpe verdadeiro superar SR₀).
> 3. Só leve adiante estratégias com DSR alto (por exemplo, > 95%).

## Por que funciona
Com N tentativas sem habilidade, o Sharpe máximo esperado cresce com √(2·ln N). Retornos com assimetria negativa e caudas grossas aumentam ainda mais o erro do Sharpe. O DSR corrige as duas coisas.[^bl2014]

## Exemplo
Uma estratégia diária com Sharpe anual de 1,0 em 5 anos parece boa. Se foi a melhor de 100 variantes com Sharpes dispersos, o SR₀ pode ficar perto de 1 e o DSR cair para perto de 50%: indistinguível de sorte. O teste `test_dsr_cai_com_numero_de_tentativas` em [`test_quant.py`](../../codigo/test_quant.py) mostra a queda do DSR com N.

## Ressalvas
- N é difícil de contar honestamente: inclui os testes de colegas, os da literatura e as variações "informais".
- Tentativas correlacionadas valem menos que N independentes; López de Prado sugere agrupar as configurações.

[^bl2014]: Bailey e López de Prado (2014), *Journal of Portfolio Management* 40(5).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Momentum cross-section (vencedores menos perdedores)](../../trades/momentum-cross-section.md), [Trend following (time-series momentum)](../../trades/trend-following.md), [Valor (barato menos caro)](../../trades/valor.md), [Carry multiativos](../../trades/carry-multiativos.md), [Baixo risco (betting against beta)](../../trades/baixo-risco.md), [Qualidade (quality minus junk)](../../trades/qualidade.md), [Carteira multifator (valor + momentum + carry + qualidade)](../../trades/multifator.md), [Pairs trading](../../trades/pares.md), [Arbitragem estatística por resíduos (PCA ou ETFs)](../../trades/stat-arb-residual.md), [Reversão de curto prazo](../../trades/reversao-curto-prazo.md), [Drift pós-resultado (PEAD)](../../trades/pead.md)
<!-- /trades:auto -->
