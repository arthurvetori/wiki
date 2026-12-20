---
type: Trading Rule
title: "Os custos decidem a estratégia: giro alto precisa de muito sinal"
description: "Muitas anomalias somem depois de custos. Estratégias com giro mensal abaixo de 50% em geral sobrevivem; acima disso, poucas. Use faixas de manutenção para girar menos."
tags: [custos, giro, capacidade, buy-hold-spread]
x-wiki-asset-class: [quant-acoes, quant-microestrutura]
x-wiki-trade-types: [reversao-curto-prazo, stat-arb-residual, momentum-cross-section, pead, multifator]
sources:
  - id: metodo
    resource: ../../fontes/metodologia-de-backtest-e-execucao.md
    title: "Referências de metodologia de backtest"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Os custos decidem a estratégia: giro alto precisa de muito sinal

> **Regra:**
> 1. Avalie toda estratégia **depois de custos** (spread, impacto, aluguel), no tamanho em que será operada.
> 2. Desconfie de estratégias com giro mensal acima de 50%.
> 3. Use uma **faixa de manutenção**: entre na posição só com sinal forte e saia só quando o sinal enfraquecer bastante (buy/hold spread).

## Por que funciona
O custo é certo; o alfa é incerto. Reduzir giro corta custo quase sem cortar sinal, porque o sinal muda pouco de um dia para outro.

## Evidência
Novy-Marx e Velikov (2016): anomalias com giro mensal abaixo de 50% em geral geram spreads líquidos significativos, poucas acima disso; a faixa de compra e manutenção é a técnica de mitigação mais eficaz; tamanho, valor e lucratividade têm a maior capacidade.[^nmv]

## Ressalvas
Frazzini, Israel e Moskowitz (2018) medem custos reais menores que as estimativas acadêmicas para um grande gestor; o custo depende muito de quem executa e de como.[^fim] Veja [custos e impacto](../../conceitos/custos-de-transacao-e-impacto.md).

[^nmv]: Novy-Marx e Velikov (2016), *Review of Financial Studies* 29(1).
[^fim]: Frazzini, Israel e Moskowitz (2018), working paper.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Reversão de curto prazo](../../trades/reversao-curto-prazo.md), [Arbitragem estatística por resíduos (PCA ou ETFs)](../../trades/stat-arb-residual.md), [Momentum cross-section (vencedores menos perdedores)](../../trades/momentum-cross-section.md), [Drift pós-resultado (PEAD)](../../trades/pead.md), [Carteira multifator (valor + momentum + carry + qualidade)](../../trades/multifator.md)
<!-- /trades:auto -->
