---
type: Concept
title: "Volatilidade: o que é e as suas quatro leituras"
description: "Volatilidade é o desvio-padrão anualizado dos retornos logarítmicos. O trader lida com quatro versões dela: futura, histórica (realizada), implícita e prevista."
tags: [volatilidade, desvio-padrao, lognormal, realizada, implicita]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
  - id: wystup2006
    resource: ../fontes/wystup-2006-fx-options-structured-products.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Volatilidade

**Definição:** a volatilidade é **um desvio-padrão, em %, dos retornos logarítmicos do ativo, num horizonte de um ano**. Com 20% de vol, um movimento de "1 desvio-padrão" num ano leva o preço, em termos de log, a cerca de ±20% do forward.[^natenberg2015]

## Como escala com o tempo
A variância cresce linearmente com o tempo, então a vol cresce com a **raiz do tempo**:

`σ_período = σ_anual × √(t)`

| Período | Fator (252 dias úteis) | 20% ao ano vira... |
|---|---|---|
| 1 dia | √(1/252) ≈ 0,063 | ≈ 1,26% por dia |
| 1 semana | √(1/52) ≈ 0,139 | ≈ 2,77% por semana |
| 1 mês | √(1/12) ≈ 0,289 | ≈ 5,77% por mês |

Regra de bolso de Natenberg: dividir a vol anual por **16** (≈ √256) dá o desvio-padrão diário aproximado.

## Por que lognormal
O modelo assume que os **retornos** (em log) são normais. Assim, os **preços** são lognormais: não ficam negativos e têm assimetria para cima. A média da distribuição de preços no vencimento é o **forward**, não o spot.[^natenberg2015]

## As quatro leituras (a analogia do clima de Natenberg)

| Leitura | Pergunta | Como obter | Página |
|---|---|---|---|
| **Futura** | Qual será a vol até o vencimento? | ninguém sabe; é o que decide o resultado | — |
| **Histórica (realizada)** | Qual foi a vol no passado? | estimadores sobre preços | [Volatilidade histórica](volatilidade-historica.md) |
| **Prevista** | Qual é a minha estimativa da futura? | modelos (médias ponderadas, EWMA, GARCH) | [Volatilidade histórica](volatilidade-historica.md) |
| **Implícita** | Qual vol o mercado está cobrando? | inverter o modelo a partir do preço | [Volatilidade implícita](volatilidade-implicita.md) |

O trader compra ou vende opções comparando a **implícita** com a sua **previsão da futura**. Se mantém a posição até o vencimento com hedge de delta, o resultado depende da **realizada**. Veja [Hedge dinâmico](hedge-dinamico.md) e [No vencimento, só a vol realizada importa](../regras/volatilidade/realizada-decide-no-vencimento.md).

## Características empíricas
- **Reversão à média:** a vol oscila em torno de um nível de longo prazo próprio de cada ativo.
- **Correlação serial (clusters):** vol alta tende a seguir vol alta.
- **Estrutura a termo:** a vol de prazos curtos varia muito mais que a de prazos longos. Veja [estrutura a termo](estrutura-a-termo-vol.md).
- **Depende do preço:** em ações, a vol sobe quando o preço cai. Em commodities, muitas vezes, sobe quando o preço sobe. Isso cria o [smile e o skew](smile-e-skew.md).

## Implementação
[`opcoes/codigo/opcoes.py`](../codigo/opcoes.py) tem estimadores de vol histórica, solver de vol implícita, vol forward e modelos de smile. Os testes estão em [`test_opcoes.py`](../codigo/test_opcoes.py).

[^natenberg2015]: Natenberg (2015), caps. 6 e 20.
