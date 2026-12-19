---
type: Concept
title: "Previsibilidade do excesso de retorno dos títulos"
description: "O prêmio de prazo esperado pode ser estimado por regressões do retorno extra sobre forwards, ciclos de juros ou macro. O debate atual diz que nível e inclinação são os preditores robustos."
tags: [term-premium, previsibilidade, forwards, cycle-factor, econometria]
sources:
  - id: cochrane2005
    resource: ../fontes/cochrane-piazzesi-2005-bond-risk-premia.md
  - id: cieslak2015
    resource: ../fontes/cieslak-povala-2015-expected-returns.md
  - id: ludvigson2009
    resource: ../fontes/ludvigson-ng-2009-macro-factors.md
  - id: bauerhamilton2018
    resource: ../fontes/bauer-hamilton-2018-robust-premia.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Previsibilidade do excesso de retorno dos títulos

**Definição:** o **excesso de retorno** de um título é o que ele rende acima de rolar o juro curto no mesmo período. Se ele é previsível, o [prêmio de prazo](term-premium.md) varia no tempo e pode ser quantificado como o **retorno extra esperado** daqui para a frente.

## Os preditores propostos (EUA, retorno de 1 ano)

| Preditor | Artigo | R² reportado | Situação |
|---|---|---|---|
| Spread forward − spot de cada prazo | Fama e Bliss (1987) | ~17% | clássico |
| Inclinação da curva | Campbell e Shiller (1991) | — | robusto |
| Fator "tenda" de forwards | [Cochrane e Piazzesi (2005)](../fontes/cochrane-piazzesi-2005-bond-risk-premia.md) | até ~43% | contestado fora da amostra |
| Fator de ciclo (yields menos inflação de tendência) | [Cieslak e Povala (2015)](../fontes/cieslak-povala-2015-expected-returns.md) | até ~60% (≈30% fora da amostra) | forte; precisa de uma medida de inflação de tendência |
| Fatores macro (atividade real) | [Ludvigson e Ng (2009)](../fontes/ludvigson-ng-2009-macro-factors.md) | ganho de ~0,25 → 0,35 | contestado |
| Só nível e inclinação | [Bauer e Hamilton (2018)](../fontes/bauer-hamilton-2018-robust-premia.md) | — | os únicos robustos com inferência correta |

## Por que os números enganam
- Regressores **persistentes** (forwards, yields, fatores macro) e retornos anuais **sobrepostos** inflam o R² e o t-estatístico. O teste de 5% pode rejeitar a nula mais da metade das vezes.[^bauerhamilton2018]
- Muitos resultados perdem força **fora da amostra** ou não dão valor econômico depois de custos.

## O que fica de útil para o trader
1. O prêmio **varia** e é **contracíclico**: é maior em recessões e em momentos de aversão a risco.
2. **Inclinação** e **nível em relação à inflação de tendência** (ou seja, o juro real) são os sinais mais confiáveis.[^cieslak2015] Isso bate com o valuation por [juro real](juro-real.md) do livro de Willer.
3. Use esses sinais para **dimensionar** a duration, não como um gatilho de entrada.

Veja a regra prática [Nível e inclinação são os preditores robustos do prêmio](../regras/curva/preditores-robustos-nivel-inclinacao.md).

[^bauerhamilton2018]: Bauer & Hamilton (2018), *Review of Financial Studies*; NBER w23480.
[^cieslak2015]: Cieslak & Povala (2015), *Review of Financial Studies* 28(10).
