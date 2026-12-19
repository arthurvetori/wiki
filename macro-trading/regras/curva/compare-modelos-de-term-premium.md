---
type: Trading Rule
title: "Confie na direção do prêmio de prazo, não no nível"
description: "As estimativas de prêmio de prazo (ACM, Kim-Wright, pesquisas) divergem no nível, mas concordam na direção. Use várias, olhe a variação e o desvio contra a própria história, e não opere um número isolado."
tags: [term-premium, acm, kim-wright, pesquisas, valuation, quantificacao]
x-wiki-asset-class: [em-rates]
x-wiki-trade-types: [receiver, payer, duration-overweight]
sources:
  - id: cohen2018
    resource: ../../fontes/cohen-hordahl-xia-2018-bis-term-premia.md
    title: "Cohen, Hördahl & Xia (2018)"
  - id: bauer2012
    resource: ../../fontes/bauer-rudebusch-wu-2012-vies.md
    title: "Bauer, Rudebusch & Wu (2012)"
  - id: acm2013
    resource: ../../fontes/adrian-crump-moench-2013-acm.md
    title: "Adrian, Crump & Moench (2013)"
  - id: kimwright2005
    resource: ../../fontes/kim-wright-2005-modelo-tres-fatores.md
    title: "Kim & Wright (2005)"
  - id: crump2018
    resource: ../../fontes/crump-eusepi-moench-2018-pesquisas.md
    title: "Crump, Eusepi & Moench (2018)"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Confie na direção do prêmio de prazo, não no nível

> **Regra:** ao usar o [prêmio de prazo](../../conceitos/term-premium.md) como valuation:
> 1. Olhe **pelo menos duas** medidas (por exemplo, ACM e Kim-Wright nos EUA, ou ACM e Focus contra DI no Brasil).
> 2. Use a **variação** e o **desvio contra a própria história** (escore z), não o nível absoluto.
> 3. Só aja quando as medidas **concordam na direção**. Quando divergem, a leitura é "incerto": reduza o tamanho.

## Por que funciona
- Os modelos discordam no nível, mas concordam na tendência e na dinâmica.[^cohen2018]
- O nível depende de escolhas de modelo e do [viés de amostra pequena](../../fontes/bauer-rudebusch-wu-2012-vies.md), que faz o prêmio absorver variação demais.[^bauer2012]
- Medidas por pesquisa dão, em média, prêmios bem menores que medidas por preço.[^crump2018] Nenhum nível é "o certo".

## Evidência
- BIS (2018): comparação de modelos nos EUA e na área do euro.
- Willer et al. (2020): receber o swap de 5 anos com o prêmio **> 1 desvio-padrão acima da própria história** deu Sharpe de 1,18, mas o sinal **não** serve para ranquear países. Veja [a regra do livro](../em-rates/valuation-juro-real-term-premium.md). Isso é coerente com esta regra: o desvio contra a própria história funciona, a comparação de níveis entre países, não.

## Como fazer, na prática
- **EUA:** baixe o ACM (Fed de NY) e o Kim-Wright (Fed Board ou FRED `THREEFYTP10`). Compare a variação em 1, 3 e 6 meses.
- **Brasil:** use a estimativa ACM dos relatórios do BCB, se houver uma recente, e a conta simples DI de 2–3 anos menos a média da Selic esperada no Focus.
- **Outros EM:** pesquisas (Consensus, bancos centrais) contra a curva de swaps nos prazos curtos. Para prazos longos, use o desvio contra a história do próprio spread 2s10s.

## Ressalvas
- As estimativas são **revisadas** quando o modelo é reestimado. O valor de hoje pode mudar amanhã sem nenhum movimento de mercado.
- Em EM, a parte de "prêmio" mistura crédito, câmbio e liquidez.
- Um prêmio alto pode continuar subindo por muito tempo (por exemplo, em crises fiscais). Valuation não é timing.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Receiver (receber juros)](../../trades/receiver.md), [Payer (pagar juros)](../../trades/payer.md), [Overweight em duration (EM rates)](../../trades/duration-overweight.md)
<!-- /trades:auto -->

[^cohen2018]: Cohen, Hördahl & Xia (2018), *BIS Quarterly Review*, setembro.
[^bauer2012]: Bauer, Rudebusch & Wu (2012), *JBES* 30(3).
[^crump2018]: Crump, Eusepi & Moench (2018), FRBNY SR 775; Coroneo & Golinski (Banque de France).
