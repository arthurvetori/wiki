---
type: Concept
title: "Volatilidade implícita"
description: "A vol que, posta no modelo, reproduz o preço de mercado. É um preço (como o mercado cota opções), não uma previsão perfeita: em média fica acima da realizada."
tags: [volatilidade, implicita, solver, premio-de-risco-de-variancia]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
  - id: clark2011
    resource: ../fontes/clark-2011-fx-option-pricing.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Volatilidade implícita

**Definição:** a vol que, colocada no [Black-Scholes](../modelos/black-scholes.md) com os demais dados de mercado, devolve o preço observado da opção. Como o preço da opção cresce com a vol (vega > 0), a inversão tem **solução única** quando o preço respeita os limites de não arbitragem.

**Por que o mercado cota em vol:** a vol implícita é uma unidade que permite comparar opções de strikes, prazos e ativos diferentes. Em FX, as opções são cotadas diretamente em vol (ATM, risk reversal e butterfly). Veja [convenções de FX](convencoes-fx.md).

## Implícita como previsão
Natenberg compara a vol implícita ATM de 3 e 12 meses do S&P 500 com a vol que **de fato** ocorreu depois (2002–2010):[^natenberg2015]
- A implícita **segue** a realizada com atraso: sobe depois que o mercado fica volátil.
- Na maior parte do tempo, a implícita ficou **acima** da realizada futura, em até ~10 pontos. Ou seja, as opções saíram "caras".
- Em 2008 houve erros enormes nos dois sentidos (implícita ~50 pontos abaixo da realizada num momento, ~20 acima em outro).

**Por que as opções tendem a ser caras:** (1) o comprador paga um **seguro** contra os raros episódios de explosão de vol; (2) quem vende cobra o custo de replicar por hedge dinâmico; (3) há imperfeições do modelo. Na literatura, essa diferença é o **prêmio de risco de variância**. Veja [Opções são caras em média, mas o seguro às vezes paga](../regras/volatilidade/opcoes-caras-em-media.md).

## Cuidados
- A vol implícita depende do **modelo** e das demais entradas (forward, juros, dividendos). Erro no forward vira erro na vol.
- Cada strike e prazo tem a sua vol: é o [smile](smile-e-skew.md) e a [estrutura a termo](estrutura-a-termo-vol.md).
- Perto do vencimento ou muito fora do dinheiro, o vega é minúsculo. Pequenos erros de preço viram grandes erros de vol.

## Implementação
```python
from opcoes import bs_price, implied_vol
p = bs_price(S=100, K=105, T=0.5, r=0.05, q=0.0, sigma=0.25, cp=1)
implied_vol(p, 100, 105, 0.5, 0.05, 0.0, cp=1)   # -> 0.25
```
O solver usa **Brent** num intervalo [1e-6, 500%], que sempre converge quando há solução. Newton-Raphson com vega é mais rápido, mas pode divergir quando o vega é pequeno. A função rejeita preços abaixo do valor intrínseco ou acima do limite superior. Código em [`opcoes.py`](../codigo/opcoes.py).

[^natenberg2015]: Natenberg (2015), cap. 20, "Implied Volatility as a Predictor of Future Volatility".
