---
type: Trading Rule
title: "Viradas de ciclo: swap de 1 ano cruzando a taxa básica"
description: "Receba juros quando o swap de 1 ano cruza a taxa básica de cima para baixo; pague quando cruza de baixo para cima (de preferência depois do último corte). Use a regra de Taylor e os discursos do BC como pistas."
tags: [taylor, virada, receiver, payer, fed-funds, discurso-bc, greenspan]
x-wiki-asset-class: [em-rates]
x-wiki-trade-types: [receiver, payer]
x-wiki-book-section: "6.3, 6.16"
sources:
  - id: willer2020
    resource: ../../fontes/willer-2020-trading-fi-fx-em.md
    title: "Willer, Chandran & Lam (2020), seção 6.3, 6.16"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Viradas de ciclo: swap de 1 ano contra a taxa básica

> **Regra:**
> - **Receba juros** quando o **swap de 1 ano cruzar a taxa básica de cima para baixo** (o mercado passou a precificar cortes).
> - **Pague juros** quando o swap de 1 ano **cruzar a taxa básica de baixo para cima**, de preferência só depois de o **último corte** do ciclo ter passado.
> - Uma **inversão** na ponta curta é o sinal para **aumentar receivers**. Uma **desinversão** é o sinal para **aumentar payers**.

## Ferramentas para achar a virada
1. **[Regra de Taylor](../../conceitos/regra-de-taylor.md):** traduz as visões de inflação e hiato em direção dos juros. Em EM, o peso da inflação é maior.
2. **Discursos do presidente do BC:** em renda fixa, "muitas vezes é o banco central que toca o sino".
3. **O próprio mercado** (o cruzamento do swap de 1 ano): entra **sem carry negativo grande**, por construção.

## Exemplos do livro
- **Greenspan, 20/02/1996** (depoimento Humphrey-Hawkins): disse que a fraqueza seria temporária. O swap de 10 anos subiu **17 bp** no dia (para 6,35%) e chegou a **7,44%** em julho. A alta seguinte só veio em março de 1997. Esse discurso marcou o fundo dos yields.
- A regra pegou os ciclos de corte de **1998 e 2001**. Em **2008**, funcionou só na **3ª tentativa** (os sinais falsos custaram pouco). Em **maio de 2019**, funcionou de primeira.
- Do lado pagador, funciona pior por causa do **prêmio de risco positivo** na curva. Funcionou razoavelmente em 2003 e 2008. Não funciona no **zero bound**, mas a maioria dos EM não tem esse limite.
- **EM:** a mesma regra vale para os grandes EM com mercado de swap líquido. Se não funcionar na 1ª vez, funciona na 2ª.

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Receiver (receber juros)](../../trades/receiver.md), [Payer (pagar juros)](../../trades/payer.md)
<!-- /trades:auto -->

[^willer2020]: Willer, Chandran & Lam (2020), seções 6.3 e 6.16.
