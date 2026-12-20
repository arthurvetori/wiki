---
type: Source
title: "Referências de XVA e regulação (Hull & White, Gregory, Andersen-Duffie-Song, Basileia)"
description: "Leituras citadas pelo Hull no cap. 9 e os documentos regulatórios que dão origem ao MVA (margem inicial obrigatória) e ao KVA (capital de risco de contraparte e de CVA)."
tags: [xva, cva, fva, mva, kva, regulacao, basileia, sa-ccr, simm]
x-wiki-citation: "Ver lista abaixo."
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Referências de XVA e regulação

## Citadas por Hull (cap. 9, leituras adicionais)
- Hull, J. C. e White, A. (2012). "The FVA Debate". *Risk*, edição de 25 anos (julho), 83–85.
- Hull, J. C. e White, A. (2014). "Valuing Derivatives: Funding Value Adjustments and Fair Value". *Financial Analysts Journal* 70(3), 46–56.
- Hull, J. C. e White, A. (2014). "Collateral and Credit Issues in Derivatives Pricing". *Journal of Credit Risk* 10(3), 3–28.
- Hull, J. C. e White, A. (2016). "XVAs: A Gap Between Theory and Practice". *Risk* 29(5), 50–52.
- Andersen, L., Duffie, D. e Song, Y. "Funding Value Adjustments". Working paper, SSRN 2746010.
- Gregory, J. (2015). *The XVA Challenge: Counterparty Credit Risk, Funding, Collateral, and Capital*. Wiley.
- Modigliani, F. e Miller, M. (1958 e 1963), *American Economic Review*: base do argumento contra FVA e KVA pelo custo médio.

## Regulação (contexto do MVA e do KVA)
| Documento | O que define | Página da wiki |
|---|---|---|
| [BCBS 279 (2014): SA-CCR](https://www.bis.org/publ/bcbs279.pdf) | exposição de contraparte para capital: `EAD = α·(RC + PFE)`, com **α = 1,4** | [KVA](../xva/kva.md) |
| [BCBS d424 (2017): Basel III finalising post-crisis reforms](https://www.bis.org/bcbs/publ/d424.pdf) | novo capital de **risco de CVA**: abordagens **BA-CVA** (básica) e **SA-CVA** (padronizada, exige aprovação); revisado em 2019–2020 | [CVA](../xva/cva.md), [KVA](../xva/kva.md) |
| [BCBS-IOSCO: margin requirements for non-centrally cleared derivatives](https://www.bis.org/bcbs/publ/d499.pdf) | margem de variação e **margem inicial** obrigatórias para derivativos não compensados entre instituições financeiras (UMR), em fases até 2022 | [MVA](../xva/mva.md) |
| ISDA SIMM | modelo padrão da indústria para calcular a margem inicial bilateral | [MVA](../xva/mva.md) |

> Os detalhes regulatórios mudam por jurisdição (por exemplo, a UE e o Reino Unido têm α diferente em certos casos) e com o tempo. Confira o texto vigente antes de usar números.
