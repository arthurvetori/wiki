---
type: Trade Type
title: "Payer (pagar juros)"
description: "Swap em que se paga a taxa fixa e se recebe a flutuante; ganha quando os juros sobem. É o trade dos ciclos de alta, com Sharpe pior que o do receiver."
tags: [juros, swap, irs, hiking]
x-wiki-asset-class: [em-rates]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Payer (pagar juros)

**O que é:** o oposto do [receiver](receiver.md). Você **paga a taxa fixa** e **recebe a flutuante**, e ganha quando os juros sobem.

## Quando usar (segundo o livro)
- De **~3 meses (em EM, ~20 dias úteis) antes do primeiro hike** até **perto do último hike**.
- Quando o **swap de 1 ano cruza a taxa básica de baixo para cima**, depois do último corte.
- **Pontas longas EM** em vendas **violentas** dos UST.
- Logo depois de uma alta de emergência (viés pagador no curto prazo).

## Por que funciona pior que o receiver
- **Prêmio de risco positivo** na curva (o carry favorece quem recebe), ciclos de alta mais curtos e risco de alta de emergência em EM.
- Alternativa "medrosa": [flattener](flattener.md).

## Regras que usam este trade

<!-- regras:auto -->
* [Alta de juros de emergência: pague no curto prazo e receba a ponta curta cerca de 1 mês depois](../regras/em-rates-eventos/alta-emergencial-juros-rates.md) - Receber antes ou no dia de uma alta de emergência perde muito; mantenha um viés pagador e comece a receber a ponta curta cerca de 1 mês depois, antes do segundo degrau da taxa.
* [Alta do prêmio de prazo dos EUA inclina as curvas EM](../regras/curva/term-premium-eua-inclina-curvas-em.md) - Choques de juros dos EUA chegam aos emergentes sobretudo pelo prêmio de prazo, o que pesa mais na ponta longa local. Alta de UST puxada por prêmio e dólar forte é o pior cenário para receivers longos em EM.
* [CGBs: juros chineses como indicador antecedente](../regras/china/cgbs-indicador-antecedente.md) - Os juros chineses seguem o ciclo chinês com atraso e muitas vezes antecedem os juros americanos, sobretudo nos fundos.
* [Como operar QE](../regras/em-rates/como-operar-qe.md) - Os Treasuries sobem até o anúncio do QE e caem depois; no fim do QE é o contrário. No zero bound, os trades de ponta curta somem e o alfa migra para EM.
* [Confie na direção do prêmio de prazo, não no nível](../regras/curva/compare-modelos-de-term-premium.md) - As estimativas de prêmio de prazo (ACM, Kim-Wright, pesquisas) divergem no nível, mas concordam na direção. Use várias, olhe a variação e o desvio contra a própria história, e não opere um número isolado.
* [Derivativos: armas de alfa em massa](../regras/portfolio/derivativos-alfa.md) - Use swaps (IRS, ND-IRS), CDS e total return swaps para operar a ponta curta, a curva e os spreads de asset swap, separar a visão de juros da de câmbio e reduzir impostos e custos.
* [Desastres naturais: receba no curto prazo e pague o rali](../regras/em-rates-eventos/desastres-naturais.md) - Depois de um desastre de mais de 1% do PIB, o swap de 2 anos cai (receiver curto, ~20 dias) e depois volta; a curva abre (2s5s, ~10 bp em 40 dias).
* [FX como restrição do BC EM: o repasse cambial](../regras/em-rates/fx-restringe-bc-em.md) - O repasse do câmbio para a inflação é a maior diferença entre EM e G10; onde juros sobem com aversão a risco, não é coerente estar otimista com juros e pessimista com a moeda.
* [No Brasil, o prêmio domina a volatilidade da curva](../regras/curva/premio-domina-curva-di.md) - Segundo o BCB, a maior parte da volatilidade das taxas de juros brasileiras vem do prêmio de risco, não das expectativas de Selic. Para operar a curva DI, monitore o prêmio, não só o Focus.
* [O trade estrutural morreu; opere o ciclo](../regras/em-rates/operar-o-ciclo.md) - O spread dos juros EM sobre o G3 oscila entre 250 e 600 bp sem tendência; o movimento do ciclo (mais de 135 bp) supera muito a compressão estrutural (~7 bp/ano).
* [Paciência: receba desde o último hike até perto do último corte](../regras/em-rates/paciencia-ultimo-hike-ultimo-corte.md) - Receivers funcionam a partir do último hike (mesmo com carry negativo) até o último corte estar próximo; payers, de cerca de 3 meses antes do primeiro hike até perto do último hike.
* [Surpresas de CPI e de BC continuam: siga o movimento do swap de 2 anos](../regras/em-rates-eventos/surpresas-cpi-e-bc.md) - Quando o swap local de 2 anos anda mais de 2 desvios-padrão num CPI ou numa reunião do BC, o movimento continua (~1 a 1,5 desvio-padrão em 20-25 dias). Escolha os países.
* [Teste do VIX: o mercado de juros é EM ou DM?](../regras/em-rates/teste-vix-em-ou-dm.md) - Se os juros sobem com a aversão a risco ou com o CDS (acima de ~100 bp), trate o país como EM; se caem, trate como DM.
* [Treasuries e a ponta longa EM: dois regimes](../regras/em-rates/ust-e-ponta-longa-em.md) - Numa venda violenta de UST, pague todas as pontas longas EM. Em regime calmo, mantenha os receivers locais e use UST pagos como hedge, mas só com EMFX estável.
* [Viradas de ciclo: swap de 1 ano cruzando a taxa básica](../regras/em-rates/virada-swap-1a-cruza-taxa-basica.md) - Receba juros quando o swap de 1 ano cruza a taxa básica de cima para baixo; pague quando cruza de baixo para cima (de preferência depois do último corte). Use a regra de Taylor e os discursos do BC como pistas.
<!-- /regras:auto -->
