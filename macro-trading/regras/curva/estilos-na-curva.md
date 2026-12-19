---
type: Trading Rule
title: "Carry, momentum e valor também funcionam na curva"
description: "Os mesmos estilos usados em FX e ações (valor = juro real, momentum = tendência dos yields, carry = inclinação mais roll-down) explicam os prêmios de nível, inclinação e curvatura."
tags: [curva, carry, momentum, valor, fatores, valor-relativo]
x-wiki-asset-class: [em-rates]
x-wiki-trade-types: [steepener, flattener, butterfly, rates-valor-relativo]
sources:
  - id: brooks2017
    resource: ../../fontes/brooks-moskowitz-2017-yield-curve-premia.md
    title: "Brooks & Moskowitz (2017)"
  - id: koijen2018
    resource: ../../fontes/koijen-et-al-2018-carry.md
    title: "Koijen, Moskowitz, Pedersen & Vrugt (2018)"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Carry, momentum e valor também funcionam na curva

> **Regra:** para decidir entre [steepener](../../trades/steepener.md), [flattener](../../trades/flattener.md) e [butterfly](../../trades/butterfly.md), ou para ranquear curvas de vários países, combine três sinais:
> - **Carry:** o retorno da posição se a curva não mudar (inclinação mais roll-down). Fique do lado com carry positivo.
> - **Momentum:** a tendência recente do spread ou dos yields. Não lute contra ela sem motivo.
> - **Valor:** o juro real do vértice (yield menos inflação esperada do mesmo prazo). Prefira o que está real e historicamente alto.

## Por que funciona
- Os prêmios ligados a nível, inclinação e curvatura são descritos melhor por esses estilos do que pelos próprios componentes principais.[^brooks2017]
- O carry prevê retornos em títulos de vários países e entre prazos de Treasuries.[^koijen2018]
- Os mesmos estilos aparecem em FX e crédito no livro de Willer (veja [momentum](../../conceitos/momentum.md) e [carry](../../conceitos/carry.md)). Um mesmo arcabouço para tudo facilita montar o portfólio.

## Evidência
- Brooks e Moskowitz (2017): painel de vários países. Valor absorve o fator nível, e carry e momentum absorvem o que inclinação e curvatura dizem sobre retornos.
- Koijen et al. (2018): carry em títulos globais e na curva de Treasuries.

## Ressalvas
- Brooks e Moskowitz é um working paper. Não confirmamos números finais de Sharpe nem o período exato da amostra.
- Os três estilos podem conflitar (por exemplo, carry positivo com momentum contra). Pese pelo risco ou use um sinal combinado.
- O carry na curva perde junto com outros carry trades em recessões globais.
- Em EM, use [ajuste por volatilidade](../../conceitos/ajuste-por-volatilidade.md) entre países, porque a volatilidade das curvas difere muito.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Steepener (aposta na inclinação da curva)](../../trades/steepener.md), [Flattener (aposta no achatamento da curva)](../../trades/flattener.md), [Butterfly (aposta na curvatura da curva)](../../trades/butterfly.md), [Valor relativo em juros (cross-country)](../../trades/rates-valor-relativo.md)
<!-- /trades:auto -->

[^brooks2017]: Brooks & Moskowitz (2017), *Yield Curve Premia*, working paper.
[^koijen2018]: Koijen, Moskowitz, Pedersen & Vrugt (2018), *Journal of Financial Economics* 127(2).
