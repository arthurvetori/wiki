---
type: Trade Type
title: "Receiver (receber juros)"
description: "Swap em que se recebe a taxa fixa e se paga a flutuante; ganha quando os juros caem. É o trade principal dos ciclos de corte."
tags: [juros, swap, irs, nd-irs, duration]
x-wiki-asset-class: [em-rates]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Receiver (receber juros)

**O que é:** num swap de juros (IRS; em mercados não conversíveis, ND-IRS), você **recebe a taxa fixa** e **paga a flutuante** (por exemplo, o CDI no Brasil ou o TIIE no México). É equivalente a ficar **comprado em duration**: ganha quando os juros caem.

## Como montar
- O tamanho é dado em **DV01** (ganho ou perda por 1 bp). Veja [DV01](../conceitos/dv01.md).
- **Carry:** com a curva positiva você ganha carry. Com a curva **invertida** (comum perto do último hike), o carry é **negativo**, e o livro diz para aceitar isso ([inversão da curva](../regras/em-rates-eventos/inversao-curva-receber.md)).
- **Vértice:** nos ciclos de corte, a **ponta curta** dá o melhor resultado para quem pode se alavancar. Investidores limitados por caixa devem ir para a **ponta longa ou o miolo**.

## Quando usar (segundo o livro)
- Do **último hike** até **perto do último corte**.
- Quando o **swap de 1 ano cruza a taxa básica de cima para baixo**.
- Quando a **inflação anual atinge o pico**.
- Depois de uma **alta de emergência**, mas só ~1 mês depois.

## Riscos
- EMFX fraco interrompe o ciclo de corte (repasse cambial). Vendas violentas dos UST. Prêmio de risco a favor do receiver, mas com risco de alta de emergência.
- Alternativa "medrosa": [steepener](steepener.md).

## Regras que usam este trade

<!-- regras:auto -->
* [Alta de juros de emergência: pague no curto prazo e receba a ponta curta cerca de 1 mês depois](../regras/em-rates-eventos/alta-emergencial-juros-rates.md) - Receber antes ou no dia de uma alta de emergência perde muito; mantenha um viés pagador e comece a receber a ponta curta cerca de 1 mês depois, antes do segundo degrau da taxa.
* [Aprenda a amar o carry negativo: curva invertida é sinal para receber](../regras/em-rates-eventos/inversao-curva-receber.md) - A inversão do 2s10s em países de juros baixos é sinal para receber o swap de 10 anos; nos de juros altos (Turquia, Índia) também funciona, mas exige cerca de 40 dias de paciência.
* [CGBs: juros chineses como indicador antecedente](../regras/china/cgbs-indicador-antecedente.md) - Os juros chineses seguem o ciclo chinês com atraso e muitas vezes antecedem os juros americanos, sobretudo nos fundos.
* [Commodities e inflação EM: receba juros nos produtores](../regras/em-rates/commodities-inflacao-em.md) - A inflação é global (o 1º componente explica 55-83%); nos produtores de commodities, commodities mais caras derrubam a inflação via câmbio. Commodities passam para o PPI, depois o CPI, depois o núcleo, depois a decisão do BC.
* [Como operar QE](../regras/em-rates/como-operar-qe.md) - Os Treasuries sobem até o anúncio do QE e caem depois; no fim do QE é o contrário. No zero bound, os trades de ponta curta somem e o alfa migra para EM.
* [Confie na direção do prêmio de prazo, não no nível](../regras/curva/compare-modelos-de-term-premium.md) - As estimativas de prêmio de prazo (ACM, Kim-Wright, pesquisas) divergem no nível, mas concordam na direção. Use várias, olhe a variação e o desvio contra a própria história, e não opere um número isolado.
* [Credibilidade e incerteza de inflação definem o nível do prêmio](../regras/curva/incerteza-inflacao-eleva-term-premium.md) - Onde a incerteza de inflação é alta (BC pouco crível, pouca independência), o prêmio de prazo é estruturalmente maior. Ganhos de credibilidade comprimem o prêmio e achatam a curva; perdas fazem bear steepening.
* [Curva inclinada paga para ficar na ponta longa](../regras/curva/curva-inclinada-paga-ponta-longa.md) - Quanto mais inclinada a curva, maior o excesso de retorno esperado da ponta longa: o carry e o roll-down não são devolvidos pelo preço, em média. Mas o prêmio some em choques de inflação.
* [Defasagens e correlações quebradas criam oportunidades](../regras/macro-global/defasagens-e-correlacoes-quebradas.md) - Quando o Fed fica dovish, receber juros EM tem melhor risco/retorno que comprar UST; quebras nas correlações macro tendem a se reverter.
* [Derivativos: armas de alfa em massa](../regras/portfolio/derivativos-alfa.md) - Use swaps (IRS, ND-IRS), CDS e total return swaps para operar a ponta curta, a curva e os spreads de asset swap, separar a visão de juros da de câmbio e reduzir impostos e custos.
* [Desastres naturais: receba no curto prazo e pague o rali](../regras/em-rates-eventos/desastres-naturais.md) - Depois de um desastre de mais de 1% do PIB, o swap de 2 anos cai (receiver curto, ~20 dias) e depois volta; a curva abre (2s5s, ~10 bp em 40 dias).
* [FX como restrição do BC EM: o repasse cambial](../regras/em-rates/fx-restringe-bc-em.md) - O repasse do câmbio para a inflação é a maior diferença entre EM e G10; onde juros sobem com aversão a risco, não é coerente estar otimista com juros e pessimista com a moeda.
* [Inflação no pico: os BCs EM param de subir juros no mês do pico](../regras/em-rates/pico-da-inflacao.md) - Em média, os BCs EM fazem o último hike exatamente no mês em que a inflação anual atinge o pico; o primeiro corte vem com o CPI 35 bp abaixo do nível do último hike, ainda 1,3 pp acima da meta.
* [Inversão da curva antecipa cortes: prepare o steepener](../regras/curva/inversao-antecipa-cortes.md) - Quando o 10y-3m ou o spread forward de curto prazo fica negativo, o mercado já precifica cortes e a recessão fica mais provável. É a janela para montar steepeners e receivers curtos.
* [No Brasil, o prêmio domina a volatilidade da curva](../regras/curva/premio-domina-curva-di.md) - Segundo o BCB, a maior parte da volatilidade das taxas de juros brasileiras vem do prêmio de risco, não das expectativas de Selic. Para operar a curva DI, monitore o prêmio, não só o Focus.
* [Nível e inclinação são os preditores robustos do prêmio](../regras/curva/preditores-robustos-nivel-inclinacao.md) - Para estimar o retorno extra esperado da duration, fique com sinais simples: inclinação da curva e nível do yield em relação à inflação de tendência. Modelos de muitos fatores costumam ser ilusão estatística.
* [O trade estrutural morreu; opere o ciclo](../regras/em-rates/operar-o-ciclo.md) - O spread dos juros EM sobre o G3 oscila entre 250 e 600 bp sem tendência; o movimento do ciclo (mais de 135 bp) supera muito a compressão estrutural (~7 bp/ano).
* [Otimista com Treasuries: juros EM superam crédito EM](../regras/macro-global/ust-bull-juros-em-vs-credito.md) - Juros locais EM têm beta positivo aos Treasuries e o crédito EM (em spread) tem beta negativo; alinhe a duration EM à visão de juros americanos.
* [Paciência: receba desde o último hike até perto do último corte](../regras/em-rates/paciencia-ultimo-hike-ultimo-corte.md) - Receivers funcionam a partir do último hike (mesmo com carry negativo) até o último corte estar próximo; payers, de cerca de 3 meses antes do primeiro hike até perto do último hike.
* [Recessão nos EUA: receba juros onde ainda há inflação](../regras/macro-global/recessao-eua-receber-em.md) - Toda recessão americana levou EM à recessão; os BCs de EM cortam com defasagem, o que cria oportunidades de receber juros.
* [Surpresas de CPI e de BC continuam: siga o movimento do swap de 2 anos](../regras/em-rates-eventos/surpresas-cpi-e-bc.md) - Quando o swap local de 2 anos anda mais de 2 desvios-padrão num CPI ou numa reunião do BC, o movimento continua (~1 a 1,5 desvio-padrão em 20-25 dias). Escolha os países.
* [Teste do VIX: o mercado de juros é EM ou DM?](../regras/em-rates/teste-vix-em-ou-dm.md) - Se os juros sobem com a aversão a risco ou com o CDS (acima de ~100 bp), trate o país como EM; se caem, trate como DM.
* [Treasuries e a ponta longa EM: dois regimes](../regras/em-rates/ust-e-ponta-longa-em.md) - Numa venda violenta de UST, pague todas as pontas longas EM. Em regime calmo, mantenha os receivers locais e use UST pagos como hedge, mas só com EMFX estável.
* [Valuation em juros: receba os maiores juros reais e pague os menores](../regras/em-rates/valuation-juro-real-term-premium.md) - Ranqueie os países pelo juro real absoluto (não relativo à própria história): receber os 3 maiores e pagar os 3 menores gera alfa; prêmio de prazo mais de 1 desvio-padrão acima da própria história é sinal para receber.
* [Viradas de ciclo: swap de 1 ano cruzando a taxa básica](../regras/em-rates/virada-swap-1a-cruza-taxa-basica.md) - Receba juros quando o swap de 1 ano cruza a taxa básica de cima para baixo; pague quando cruza de baixo para cima (de preferência depois do último corte). Use a regra de Taylor e os discursos do BC como pistas.
<!-- /regras:auto -->
