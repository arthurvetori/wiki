---
type: Source
title: "Trading Fixed Income and FX in Emerging Markets: A Practitioner's Guide"
description: Livro de Dirk Willer, Ram Bala Chandran e Kenneth Lam (Wiley, 2020) com regras de trading testadas em dados para EMFX, juros locais e crédito de mercados emergentes.
resource: urn:isbn:9781119598992
tags: [livro, mercados-emergentes, emfx, em-rates, em-credit]
author: [Dirk Willer, Ram Bala Chandran, Kenneth Lam]
publisher: John Wiley & Sons
year: 2020
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Trading Fixed Income and FX in Emerging Markets (Willer, Chandran, Lam, 2020)

**Ideia central:** os autores testam em dados históricos (backtests de 2002/2003 a 2018/2019, sem custos de transação) regras práticas para ganhar alfa em mercados emergentes (EM). O livro mostra o que funciona e também o que **não** funciona, mesmo quando todo mundo acha que funciona.

> Esta wiki resume e reescreve as ideias do livro com outras palavras, para estudo. Ela não substitui o livro. Os números citados vêm dos backtests dos autores e valem para o período estudado.

## Capítulos e regras extraídas

| Cap. | Tema | Regras |
|---|---|---|
| 1 | Onde estão as oportunidades | [Visão geral do cap. 1](../regras/macro-global/em-como-fonte-de-alfa.md) |
| 2 | Regras de macro global | [regras/macro-global](../regras/macro-global/index.md) |
| 3 | China | [regras/china](../regras/china/index.md) |
| 4 | Como operar EMFX | [regras/emfx](../regras/emfx/index.md) |
| 5 | EMFX: guia de eventos | [regras/emfx-eventos](../regras/emfx-eventos/index.md) |
| 6 | Juros EM: o ciclo | [regras/em-rates](../regras/em-rates/index.md) |
| 7 | Juros reais (linkers) | [regras/linkers](../regras/linkers/index.md) |
| 8 | Juros EM: guia de eventos | [regras/em-rates-eventos](../regras/em-rates-eventos/index.md) |
| 9 | Crédito EM | [regras/em-credit](../regras/em-credit/index.md) |
| 10–11 | Portfólio, big data, ML | [regras/portfolio](../regras/portfolio/index.md) |

## Metodologia dos autores (importante para ler os números)

- Os backtests costumam assumir **custo de transação zero** e não usam overlay de gestão de risco.
- As amostras são pequenas (poucos ciclos do Fed, poucas eleições). Por isso os autores só aceitam uma regra quando ela também tem uma **explicação econômica ou comportamental** plausível.
- Montagem típica de cesta: as **4 melhores contra as 4 piores** moedas de um ranking, com **ajuste por volatilidade** (veja [ajuste por volatilidade](../conceitos/ajuste-por-volatilidade.md)).
- Métrica principal: [information ratio (IR)](../conceitos/information-ratio.md).
- O texto foi escrito em 2018–2019 e não foi atualizado depois de 2020, de propósito, para que o período seguinte funcione como teste fora da amostra.
