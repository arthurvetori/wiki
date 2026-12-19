---
type: Source
title: "Expected Returns in Treasury Bonds (Cieslak & Povala, 2015)"
description: "Separa os yields em tendência de inflação esperada e 'ciclos' de juros. Um fator feito dos ciclos prevê o excesso de retorno de um ano dos Treasuries com R² de até ~60%."
resource: https://ideas.repec.org/a/oup/rfinst/v28y2015i10p2859-2901..html
tags: [artigo, term-premium, previsibilidade, cycle-factor, inflacao]
author: [Anna Cieslak, Pavol Povala]
publisher: Review of Financial Studies
year: 2015
x-wiki-citation: "Cieslak, A. & Povala, P. (2015). Expected Returns in Treasury Bonds. Review of Financial Studies, 28(10), 2859-2901."
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Cieslak & Povala (2015): o fator de ciclo

**Ideia central:** cada yield tem duas partes:
1. uma **tendência lenta**, ligada à **inflação esperada de longo prazo**, que move toda a curva;
2. um **ciclo** específico de cada prazo: o desvio do yield em relação a essa tendência.

Um fator comum construído a partir dos ciclos (`cf`) prevê o excesso de retorno de um ano dos Treasuries de **todos** os prazos.

**Resultados:**
- R² de até ~60% dentro da amostra, e cerca de 30% fora da amostra na versão de working paper.
- O fator **engloba** o fator "tenda" de [Cochrane e Piazzesi (2005)](cochrane-piazzesi-2005-bond-risk-premia.md).
- O prêmio varia mais rápido que o ciclo econômico e não tem correlação com as expectativas de juro curto.

**Intuição para o trader:** o yield está "caro" ou "barato" **em relação à inflação de tendência**, não em termos absolutos. Yield longo muito acima da inflação de tendência sinaliza prêmio alto. É a mesma lógica do [juro real](../conceitos/juro-real.md) usado como valuation no livro de Willer.

**Onde aparece na wiki:**
- [Previsibilidade do excesso de retorno dos títulos](../conceitos/previsibilidade-excesso-retorno.md)
