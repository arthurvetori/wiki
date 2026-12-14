---
type: Trading Rule
title: "Valuation de breakeven: meta, inflação corrente e pesquisas"
description: "Compre inflação quando o breakeven de 5 anos cair abaixo do centro da meta ou ficar 3-3,5 pp abaixo da inflação corrente; venda quando ficar 1,5-2,5 pp acima. No Brasil, breakeven de 4 anos abaixo da pesquisa de 1 ano é sinal de compra."
tags: [breakeven, meta-de-inflacao, focus, brasil, valuation]
x-wiki-asset-class: [em-rates]
x-wiki-trade-types: [linker-breakeven]
x-wiki-book-section: "7.3"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 7.3"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Valuation de breakeven

> **Regra:**
> 1. **Compre inflação** (breakeven) quando o **breakeven de 5 anos ficar abaixo do centro da meta**. Isso é raro e passageiro: **5%** do tempo no Brasil, **7%** na Colômbia, **8%** no México. Exceção: no Chile, ele pode ficar abaixo da meta por muito tempo.
> 2. **Breakeven contra a inflação corrente:** **3 a 3,5 pp abaixo** é o extremo para **comprar** inflação, e **1,5 a 2,5 pp acima** é o extremo para **vender**. Esse sinal não vale quando a inflação está em queda clara.
> 3. **Breakeven contra a pesquisa de expectativas:** se (breakeven de 4 anos − expectativa de 1 ano) / breakeven **ficar abaixo de zero**, o prêmio de risco de inflação está baixo demais. **Compre breakeven.** Perto de **+30%** marcou topos (2015 e 2018 no Brasil).
> 4. **Os melhores trades** surgem quando valuation e momentum se alinham. Exemplos: breakeven deprimido **e** fim de ciclo de corte, ou breakeven esticado **e** fim de ciclo de alta. Aí é hora de "entrar com tudo".

## Lógica de valuation
- Comece com a visão sobre o **nominal** (BC e juros globais), depois forme uma visão sobre o **breakeven de longo prazo**. O resultado é o juro real "justo". Isso é mais robusto que derivar o juro real de rating ou CDS.
- O breakeven longo costuma ficar **um pouco acima do teto da meta**: o mercado dá o benefício da dúvida ao BC, mas cobra um prêmio.
- O mercado forma a expectativa de 5 anos olhando mais a **inflação corrente** que a média de 5 anos (dá peso demais ao curto prazo).

## Exemplo do livro: Brasil (desde 2013)
- Inflação mediana de **6,4%**. O Brasil erra a meta em média por **1,7 pp** e fica na meta ou abaixo só **28%** dos meses. Colômbia e México erram por ~1,1 pp. O Chile tem a menor inflação (2,85%), mas é volátil.
- Com a inflação acima de 6% (o teto da época), o breakeven ficou **abaixo** do CPI, mas o acompanhou com atraso.
- Com a inflação abaixo da meta por quase um ano, o breakeven de 5 anos **não rompeu 4,5%** (o centro da meta na época). Comprar breakeven na meta foi seguro em termos de ganho de capital, embora o carry possa ser negativo.
- Os breakevens **antecipam a desinflação**, mas não avisam bem sobre alta de inflação (no miolo da curva).
- Atenção: a meta do Brasil estava caindo (4,5% em 2018 → 3,75% em 2021). Os níveis exatos mudam, mas o método continua o mesmo.

## Estrutural?
- Os autores são **céticos** de que a inflação sumiu de vez. Em EM pode haver uma tendência lenta de baixa (mais serviços, menos commodities), mas os picos de EMFX continuam gerando inflação.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Linkers e breakeven de inflação](../../trades/linker-breakeven.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seções 7.3–7.4.
