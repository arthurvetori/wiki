---
type: Trading Rule
title: "Baixo risco depende de alavancagem barata"
description: "O prêmio de baixo beta vem de quem não pode se alavancar. Para capturá-lo é preciso alavancar a perna de baixo beta, e a estratégia perde quando o financiamento aperta."
tags: [baixo-risco, bab, alavancagem, financiamento]
x-wiki-asset-class: [quant-acoes, quant-multiativos]
x-wiki-trade-types: [baixo-risco, risk-parity]
sources:
  - id: fatores
    resource: ../../fontes/fatores-e-anomalias.md
    title: "Referências de fatores e anomalias"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Baixo risco depende de alavancagem barata

> **Regra:**
> 1. Na versão long-short, alavanque a perna de baixo beta até beta 1; sem isso, o retorno vira aposta contra o mercado.
> 2. Monitore as condições de financiamento (spreads de funding, TED, margem): quando apertam, reduza.
> 3. Controle a exposição a juros e a setores defensivos.

## Por que funciona
Investidores com restrição de alavancagem compram ativos de beta alto e encarecem esses ativos; quem pode se alavancar lucra comprando o lado esquecido.

## Evidência
Frazzini e Pedersen (2014): o BAB tem retorno ajustado ao risco positivo em várias classes, e o modelo prevê que ele perde quando as restrições de financiamento apertam, o que os dados confirmam.[^fp2014] Asness, Frazzini e Pedersen (2012) usam o mesmo argumento para a paridade de risco.[^afp2012]

## Ressalvas
Parte do retorno pode vir de detalhes de construção (estimação do beta, pesos iguais em small caps). Versões long-only (baixa volatilidade) dependem mais do setor e dos juros.

[^fp2014]: Frazzini e Pedersen (2014), *Journal of Financial Economics* 111(1).
[^afp2012]: Asness, Frazzini e Pedersen (2012), *Financial Analysts Journal* 68(1).

## Tipos de trade

<!-- trades:auto -->
Tipos de trade: [Baixo risco (betting against beta)](../../trades/baixo-risco.md), [Risk parity (paridade de risco)](../../trades/risk-parity.md)
<!-- /trades:auto -->
