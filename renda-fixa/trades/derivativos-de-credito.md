---
type: Trade Type
title: "Derivativos de crédito (CDS, CLN, TRS, opções de spread)"
description: "Instrumentos que transferem risco de crédito sem vender o ativo: CDS e CLN para default, opções de spread para a variação de qualidade de crédito e total return swaps para replicar o desempenho do ativo."
tags: [cds, cln, total-return-swap, credit-spread-option, credito]
x-wiki-asset-class: [renda-fixa]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Derivativos de crédito (CDS, CLN, TRS, opções de spread)

**Três famílias (cap. 16.2):**
1. **Proteção contra default:** **CDS** (o comprador paga um prêmio periódico e recebe a perda em caso de evento de crédito) e **CLN** (nota cujo principal cai se houver default).
2. **Derivativos de spread:** opções e forwards sobre o **spread de crédito**.
3. **Réplica de desempenho:** **total return swap** e notas ligadas ao retorno total.[^martellini2003]

**Motivação:** os bancos diversificam o risco sem vender a carteira e administram o capital regulatório. Os investidores acessam crédito sem comprar o título.

**Apreçamento:** modelos de [forma reduzida](../modelos/modelos-de-credito.md) e métodos numéricos. Não há fórmulas fechadas em geral.

**Em macro-trading:** veja [curva de CDS](../../macro-trading/trades/cds-curva.md) e as regras de [crédito EM](../../macro-trading/regras/em-credit/index.md).

## Regras que usam este trade

<!-- regras:auto -->
* [MBS: modele o caminho dos juros e o pré-pagamento](../regras/risco/mbs-modele-o-caminho.md) - O valor de um MBS depende de como os juros chegaram até hoje (burnout) e de quanto as pessoas vão refinanciar. Use Monte Carlo com um modelo de pré-pagamento e trate a convexidade negativa como risco central.
* [O spread de crédito paga bem mais que a perda esperada](../regras/credito/spread-paga-mais-que-a-perda-esperada.md) - As probabilidades de default implícitas nos spreads são muitas vezes maiores que as históricas (no exemplo do livro, mais de 10× para um A). Carregar crédito IG tende a pagar, mas o prêmio é compensação por perdas em recessão.
<!-- /regras:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003).
