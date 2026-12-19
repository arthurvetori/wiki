---
type: Source
title: "Yield Curve Spread Trades (CME Group, material educacional)"
description: "Material da CME sobre como montar steepeners, flatteners e butterflies com futuros de Treasury em proporções neutras em DV01."
resource: https://www.cmegroup.com/education/files/yield-curve-spread-trades.pdf
tags: [pratica, futuros, dv01, steepener, flattener, execucao]
author: [CME Group]
publisher: CME Group
x-wiki-citation: "CME Group. Yield Curve Spread Trades; Trading the Treasury Yield Curve; Treasury Inter-Commodity Spreads (ICS) Overview. Material educacional."
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Yield Curve Spread Trades (CME Group)

**O que traz:** a mecânica de execução de trades de curva com futuros listados.
- Em **preço** de futuro, o steepener **compra** o vencimento curto e **vende** o longo. O flattener faz o contrário.
- As pernas têm DV01 diferentes. Por isso o trade usa uma **razão de contratos** (por exemplo, mais contratos de 2 anos para cada contrato de 10 anos). A sobra de DV01 (o "rabo") é zerada com alguns contratos extras.
- A CME lista **inter-commodity spreads (ICS)** de Treasury em razões neutras em DV01 já definidas, o que elimina o risco de executar uma perna e não a outra.

> Esta é uma fonte de **prática**, não de evidência. As razões mudam com os contratos: confira as especificações atuais no site da CME.

**Onde aparece na wiki:**
- [Steepener](../trades/steepener.md), [Flattener](../trades/flattener.md) e [Butterfly](../trades/butterfly.md)
- [Pese trades de curva por beta, não só por DV01](../regras/curva/pese-curva-por-beta.md)
