---
type: Trade Type
title: "Variance swap e contratos de volatilidade"
description: "Troca a variância realizada por um strike fixado hoje. É a exposição mais pura à vol realizada, sem precisar de hedge de delta, e pode ser replicada por uma faixa de opções ponderada por 1/K²."
tags: [variance-swap, volatility-swap, vix, vol-realizada]
x-wiki-asset-class: [opcoes-geral, opcoes-fx]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
  - id: wystup2006
    resource: ../fontes/wystup-2006-fx-options-structured-products.md
  - id: clark2011
    resource: ../fontes/clark-2011-fx-option-pricing.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Variance swap e contratos de volatilidade

**Payoff:** `Notional_var × (σ²_realizada − K_var)`. Natenberg (cap. 25) separa contratos de vol **realizada** (variance e vol swaps) e de vol **implícita** (futuros e opções de VIX).

**Replicação:** uma carteira estática de puts e calls OTM com pesos proporcionais a `1/K²`, mais hedge de delta, replica a variância. Por isso, o strike justo depende de **todo o smile**: com skew, a variância fica acima da vol ATM ao quadrado.

**Variance contra volatility swap:**
| | Variance swap | Volatility swap |
|---|---|---|
| Payoff | linear na **variância** | linear na **vol** |
| Replicação | estática com opções | exige modelo (convexidade) |
| Convexidade | comprado ganha mais em explosões de vol | — |
| Strike | ≥ strike do vol swap (ajuste de convexidade) | — |

**Uso:** apostar no prêmio de risco de variância (vender variância costuma pagar em média, com perdas grandes em crises). Veja [Opções são caras em média](../regras/volatilidade/opcoes-caras-em-media.md). Também serve para hedgear o vega de books de opções.

**Detalhes práticos (Clark 9.7):** a observação é diária, com regras para dias sem fixing e um teto (cap) na variância comum em emergentes.

## Regras que usam este trade

<!-- regras:auto -->
* [No vencimento, só a vol realizada importa](../regras/volatilidade/realizada-decide-no-vencimento.md) - Quanto mais tempo a posição fica aberta com hedge de delta, mais o resultado depende da vol realizada e menos da implícita. Até o vencimento, a implícita só muda a marcação no meio do caminho.
* [Não use vol local pura para produtos que dependem do smile forward](../regras/risco-de-modelo/vol-local-nao-serve-para-smile-forward.md) - A vol local fita as vanillas de hoje, mas prevê um smile futuro achatado demais. Forward starts, cliquets e opções compostas ficam mal precificados; use vol estocástica ou LSV.
* [Opções são caras em média, mas o seguro às vezes paga](../regras/volatilidade/opcoes-caras-em-media.md) - Na maior parte do tempo, a vol implícita fica acima da realizada que vem depois: vender vol paga em média. Mas os poucos episódios em que a implícita fica muito abaixo geram perdas grandes.
* [Preveja a vol combinando a vol recente com a média de longo prazo](../regras/volatilidade/previsao-mistura-recente-e-media.md) - A vol reverte à média e tem correlação serial. Para opções curtas, pese mais a vol recente; para longas, a média de longo prazo. Use a janela histórica mais próxima do prazo da opção.
<!-- /regras:auto -->
