---
type: Trading Rule
title: "Exija t acima de 3 para um sinal novo"
description: "Com centenas de fatores já testados, o corte usual t > 2 aceita muitos falsos positivos. Um fator novo deveria ter t acima de cerca de 3, e mesmo assim muitos publicados não replicam."
tags: [multiplos-testes, significancia, replicacao, overfitting]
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
# Exija t acima de 3 para um sinal novo

> **Regra:**
> 1. Para aceitar um sinal novo, exija **t > 3** (não 2) no retorno long-short ou no alfa.
> 2. Desconfie mais quanto mais parecido ele for com coisas já testadas e quanto menos razão econômica tiver.
> 3. Teste com pesos por valor de mercado e sem microcaps antes de acreditar.

## Por que funciona
Quando muitos pesquisadores testam muitas variáveis nos mesmos dados, alguns resultados significativos aparecem por acaso. Harvey, Liu e Zhu (2016) ajustam para o número de testes já feitos na literatura e chegam ao corte de ~3,0.[^hlz2016]

## Evidência
- Hou, Xue e Zhang (2020) replicam 452 anomalias e, com pesos por valor e sem microcaps, a maioria não passa nem em t > 1,96.[^hxz2020]
- Contraponto: Jensen, Kelly e Pedersen (2023), com um modelo bayesiano que agrupa fatores parecidos, concluem que a maioria replica e funciona fora dos EUA.[^jkp2023] A diferença está no método; os dois concordam que sinais isolados e fracos merecem ceticismo.

## Ressalvas
- O corte de 3 é resultado do modelo deles, não uma lei. O importante é **descontar o número de tentativas** ([overfitting](../../conceitos/overfitting-e-multiplos-testes.md)).
- Para fatores com forte razão econômica e evidência em várias classes de ativo, a exigência pode ser menor.

[^hlz2016]: Harvey, Liu e Zhu (2016), *Review of Financial Studies* 29(1).
[^hxz2020]: Hou, Xue e Zhang (2020), *Review of Financial Studies* 33(5).
[^jkp2023]: Jensen, Kelly e Pedersen (2023), *Journal of Finance* 78(5).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Momentum cross-section (vencedores menos perdedores)](../../trades/momentum-cross-section.md), [Trend following (time-series momentum)](../../trades/trend-following.md), [Valor (barato menos caro)](../../trades/valor.md), [Carry multiativos](../../trades/carry-multiativos.md), [Baixo risco (betting against beta)](../../trades/baixo-risco.md), [Qualidade (quality minus junk)](../../trades/qualidade.md), [Carteira multifator (valor + momentum + carry + qualidade)](../../trades/multifator.md), [Pairs trading](../../trades/pares.md), [Arbitragem estatística por resíduos (PCA ou ETFs)](../../trades/stat-arb-residual.md), [Reversão de curto prazo](../../trades/reversao-curto-prazo.md), [Drift pós-resultado (PEAD)](../../trades/pead.md)
<!-- /trades:auto -->
