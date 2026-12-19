---
type: Source
title: "An Arbitrage-Free Three-Factor Term Structure Model (Kim & Wright, 2005)"
description: "O modelo de três fatores latentes do Federal Reserve Board, cuja estimativa de prêmio de prazo (Kim-Wright) é publicada pelo Fed e pelo FRED."
resource: https://www.federalreserve.gov/pubs/feds/2005/200533/200533abs.html
tags: [artigo, term-premium, modelo-afim, kim-wright, fed]
author: [Don H. Kim, Jonathan H. Wright]
publisher: Federal Reserve Board, FEDS 2005-33
year: 2005
x-wiki-citation: "Kim, D. H. & Wright, J. H. (2005). An Arbitrage-Free Three-Factor Term Structure Model and the Recent Behavior of Long-Term Yields and Distant-Horizon Forward Rates. FEDS 2005-33."
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Kim & Wright (2005): o modelo de três fatores do Fed

**Ideia central:** um modelo afim gaussiano padrão com **três fatores latentes**, ajustado aos Treasuries desde 1990. Ele separa o yield em **expectativa da trajetória do juro curto** e **prêmio de prazo**. Descende do modelo de Kim e Orphanides, que usa pesquisas de previsão para disciplinar as expectativas ([fonte](kim-orphanides-2012-pesquisas.md)).

**Resultado do artigo:** o artigo usa o modelo para explicar o comportamento recente (meados dos anos 2000) dos yields longos e das forwards distantes, que estavam baixos mesmo com o Fed subindo juros. Uma versão com inflação atribui cerca de **dois terços** da queda do prêmio nominal ao **prêmio real**, e o resto à menor compensação por risco de inflação.

**Dados:** o Fed publica as séries atualizadas na página *Three-Factor Nominal Term Structure Model*. O FRED tem, por exemplo, o prêmio de 10 anos (`THREEFYTP10`). Os parâmetros atuais não são os mesmos do artigo de 2005.

**Onde aparece na wiki:**
- [Como medir o prêmio de prazo](../conceitos/medir-term-premium.md)
- [Confie na direção do prêmio de prazo, não no nível](../regras/curva/compare-modelos-de-term-premium.md)
