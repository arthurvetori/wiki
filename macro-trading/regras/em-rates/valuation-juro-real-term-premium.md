---
type: Trading Rule
title: "Valuation em juros: receba os maiores juros reais e pague os menores"
description: "Ranqueie os países pelo juro real absoluto (não relativo à própria história): receber os 3 maiores e pagar os 3 menores gera alfa; prêmio de prazo mais de 1 desvio-padrão acima da própria história é sinal para receber."
tags: [valuation, juro-real, term-premium, slope, cds]
x-wiki-asset-class: [em-rates]
x-wiki-trade-types: [rates-valor-relativo, receiver]
x-wiki-book-section: "6.19-6.22"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 6.19-6.22"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Valuation em juros EM

> **Regra:**
> 1. **Juro real:** **receba o swap de 5 anos dos 3 países com maior juro real e pague os 3 com menor**, com rebalanceamento mensal. Use o juro real **absoluto**, não relativo à história do próprio país.
> 2. **Prêmio de prazo:** **receba o swap de 5 anos quando o term premium estiver mais de 1 desvio-padrão acima** da média móvel de 3 meses. Não use o term premium para ranquear países.
> 3. **Inclinação ajustada:** receba as curvas que estão **mais inclinadas do que deveriam** dado o nível dos juros (resíduo da regressão de 2s5s contra 2s) e pague as mais planas. Não opere isso sozinho.
> 4. **Crédito:** só pesa no valuation para créditos fracos (**CDS acima de ~200 bp**).

## Evidência
- **Juro real (2009–2018):** o maior retorno vem de deflacionar pelo **centro da meta**. O maior Sharpe vem da **inflação média dos 5 anos anteriores**. Normalizar pela história do país **piora muito** o resultado: "o mercado liga para juro real alto em termos absolutos".
- **Term premium** (modelo ACM, Kiguel e Willer 2019): receber com prêmio mais de 1 desvio-padrão acima deu **Sharpe 1,18**, contra 0,88 de comprar e segurar. Melhor em CEEMEA e Latam. Pagar com prêmio baixo funciona menos (talvez abaixo de zero). Cuidado: prêmio baixo às vezes coincide com cortes esperados.
- **Inclinação:** o rank trimestral 5 contra 5, ajustado por beta, tem algum valor, mas Sharpe insuficiente.
- O valuation funciona melhor para horizontes **longos**. Para 3 a 6 meses, o momentum do ciclo domina.

## Veja também
- [Juro real](../../conceitos/juro-real.md)
- [Prêmio de prazo](../../conceitos/term-premium.md)

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Valor relativo em juros (cross-country)](../../trades/rates-valor-relativo.md), [Receiver (receber juros)](../../trades/receiver.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seções 6.19–6.22.
