---
type: Concept
title: "Como medir o prêmio de prazo (term premium)"
description: "Os quatro jeitos de quantificar o prêmio de risco da curva (modelos afins, pesquisas, regressões de retorno e decomposição real/nominal), onde achar os dados e por que os números divergem."
tags: [term-premium, acm, kim-wright, pesquisas, modelo-afim, quantificacao]
sources:
  - id: acm2013
    resource: ../fontes/adrian-crump-moench-2013-acm.md
  - id: kimwright2005
    resource: ../fontes/kim-wright-2005-modelo-tres-fatores.md
  - id: kimorphanides2012
    resource: ../fontes/kim-orphanides-2012-pesquisas.md
  - id: cohen2018
    resource: ../fontes/cohen-hordahl-xia-2018-bis-term-premia.md
  - id: bauer2012
    resource: ../fontes/bauer-rudebusch-wu-2012-vies.md
  - id: crump2018
    resource: ../fontes/crump-eusepi-moench-2018-pesquisas.md
  - id: bcb-premio
    resource: ../fontes/bcb-premio-risco-curva-di.md
  - id: chernov2022
    resource: ../fontes/chernov-creal-hordahl-2022-em-local.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Como medir o prêmio de prazo

**O problema:** o yield de um título longo é igual a **média dos juros curtos esperados** mais o **prêmio de prazo**. Só o yield é observável. Toda medida de prêmio depende de como se estima a expectativa. Por isso existem vários números para o "mesmo" prêmio. Veja a definição em [prêmio de prazo](term-premium.md).

## Os quatro métodos

| Método | Como estima a expectativa | Exemplos | Pontos fortes | Pontos fracos |
|---|---|---|---|---|
| **1. Modelo afim sem arbitragem** | dinâmica estatística dos fatores da curva | [ACM](../fontes/adrian-crump-moench-2013-acm.md) (5 componentes principais, OLS); [Kim-Wright](../fontes/kim-wright-2005-modelo-tres-fatores.md) (3 fatores latentes) | diário, todos os prazos, consistente | viés de amostra pequena; o nível depende do modelo |
| **2. Modelo + pesquisas** | dinâmica dos fatores disciplinada por previsões de mercado | [Kim e Orphanides (2012)](../fontes/kim-orphanides-2012-pesquisas.md) | menos viés de amostra pequena | pesquisas curtas e com pouca frequência |
| **3. Pesquisas direto** | média das previsões profissionais para o juro curto | [Crump, Eusepi e Moench (2018)](../fontes/crump-eusepi-moench-2018-pesquisas.md); no Brasil, Focus contra DI | simples, sem modelo | prazos longos mal cobertos; pesquisa ≠ expectativa do mercado |
| **4. Regressão do excesso de retorno** | não estima a expectativa: prevê direto o retorno extra | [Cochrane-Piazzesi](../fontes/cochrane-piazzesi-2005-bond-risk-premia.md), [Cieslak-Povala](../fontes/cieslak-povala-2015-expected-returns.md) | mede o prêmio **esperado** à frente, que é o que interessa para trading | dentro da amostra; problemas de inferência (veja [previsibilidade](previsibilidade-excesso-retorno.md)) |

Há ainda a **decomposição real/nominal**, que usa títulos indexados para separar o [prêmio de risco de inflação](premio-risco-inflacao.md).

## O que os métodos concordam e discordam
- **Discordam no nível, concordam na direção.** Nos EUA e na área do euro, os modelos dão níveis diferentes, mas tendência e dinâmica parecidas.[^cohen2018]
- **O viés empurra a variação para o prêmio.** Modelos sem correção acham expectativas estáveis demais e um prêmio que absorve quase todo o movimento dos yields longos.[^bauer2012]
- **Pesquisas dão prêmio menor.** Num estudo, o prêmio de 10 anos por pesquisa fica, em média, 1,2 ponto percentual abaixo do prêmio por preço.[^crump2018]
- **Prêmios são globais.** Eles se correlacionam muito entre moedas, ao contrário das expectativas.[^cohen2018]

## Onde achar os dados
- **ACM:** Fed de Nova York, prazos de 1 a 10 anos, diário desde 1961.
- **Kim-Wright:** Federal Reserve Board (*Three-Factor Nominal Term Structure Model*); no FRED, por exemplo, `THREEFYTP10`.
- **Brasil:** o BCB publica estimativas ACM da curva DI em boxes dos relatórios (2022 e 2025).[^bcb]
- **Pesquisas:** Survey of Professional Forecasters e Blue Chip (EUA); Focus (Brasil).

## Em mercados emergentes
- As amostras são curtas e os juros, persistentes: o pior caso para o viés de amostra pequena. Use pesquisas ou correção de viés.
- O yield em moeda local também carrega **risco de crédito** e **risco cambial**, que interagem.[^chernov2022] Um "prêmio de prazo" estimado com modelo dos EUA mistura esses riscos.
- No livro de Willer, receber o swap de 5 anos com o prêmio **mais de 1 desvio-padrão acima da própria história** funcionou. Usar o desvio em relação à própria história, e não o nível, contorna parte do problema de nível. Veja [valuation por juro real e prêmio de prazo](../regras/em-rates/valuation-juro-real-term-premium.md).

[^cohen2018]: Cohen, Hördahl & Xia (2018), *BIS Quarterly Review*, setembro.
[^bauer2012]: Bauer, Rudebusch & Wu (2012), *JBES* 30(3).
[^crump2018]: Crump, Eusepi & Moench (2018), FRBNY SR 775; comparação de Coroneo & Golinski (Banque de France).
[^bcb]: BCB, RI de dez/2022 e RPM de jun/2025.
[^chernov2022]: Chernov, Creal & Hördahl (2022), *Journal of International Economics*.
