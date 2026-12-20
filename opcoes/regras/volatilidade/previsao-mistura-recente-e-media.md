---
type: Trading Rule
title: "Preveja a vol combinando a vol recente com a média de longo prazo"
description: "A vol reverte à média e tem correlação serial. Para opções curtas, pese mais a vol recente; para longas, a média de longo prazo. Use a janela histórica mais próxima do prazo da opção."
tags: [previsao, reversao-a-media, correlacao-serial, garch, cone]
x-wiki-asset-class: [opcoes-geral]
x-wiki-trade-types: [straddle, calendar, variance-swap]
x-wiki-book-section: "20"
sources:
  - id: natenberg2015
    resource: ../../fontes/natenberg-2015-option-volatility-pricing.md
    title: "Natenberg (2015), cap. 20"
  - id: wystup2006
    resource: ../../fontes/wystup-2006-fx-options-structured-products.md
    title: "Wystup (2006), seção 1.3.10"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Preveja a vol combinando a vol recente com a média de longo prazo

> **Regra:** monte a previsão da vol futura assim:
> 1. Calcule a vol realizada em várias janelas (por exemplo, 1, 3, 6 e 12 meses) e a **média de longo prazo** do ativo.
> 2. Dê mais peso à janela **mais parecida com o prazo da opção** (correlação serial).
> 3. Quanto mais longo o prazo, mais puxe a previsão para a **média de longo prazo** (reversão).
> 4. Compare com o **cone de vol**: uma implícita fora da faixa histórica para aquele prazo é sinal forte.

## Por que funciona
- **Correlação serial:** a vol do próximo período tende a ficar perto da do último período de mesma duração.
- **Reversão à média:** a vol oscila em torno de uma faixa própria do ativo. Natenberg mostra o ouro sempre voltando para 10–20% em 2001–2010, apesar de máximas acima de 40%.[^natenberg2015]
- **Estrutura a termo:** a variação da vol realizada diminui com o tamanho da janela (o cone se estreita). Prever a vol longa é mais fácil, mas o erro pesa mais, porque o vega é maior.

## Implementação
`garch11_forecast` em [`opcoes.py`](../../codigo/opcoes.py) faz isso de forma estatística: a previsão para h períodos à frente converge para `ω/(1−α−β)`. Veja [volatilidade histórica](../../conceitos/volatilidade-historica.md).

## Ressalvas
- A média de longo prazo também muda (regimes).
- EWMA não tem reversão à média. Use-o só para horizontes curtos.
- Eventos conhecidos (eleições, decisões de BC, resultados) exigem um ajuste à parte. Veja a regra de [eleições do livro de Willer](../../../macro-trading/regras/emfx-eventos/eleicoes-em-padrao.md).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Straddle](../../trades/straddle.md), [Calendar spread (e time butterfly)](../../trades/calendar.md), [Variance swap e contratos de volatilidade](../../trades/variance-swap.md)
<!-- /trades:auto -->

[^natenberg2015]: Natenberg (2015), cap. 20.
[^wystup2006]: Wystup (2006), seção 1.3.10.
