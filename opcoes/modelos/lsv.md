---
type: Concept
title: "Volatilidade local-estocástica (LSV)"
description: "Combina uma vol estocástica (Heston) com um fator local A(S,t) calibrado para fitar as vanillas. O 'mix' entre as partes controla a dinâmica do smile e o preço das barreiras."
tags: [modelos, lsv, vol-local, vol-estocastica, barreiras, calibracao]
sources:
  - id: clark2011
    resource: ../fontes/clark-2011-fx-option-pricing.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Volatilidade local-estocástica (LSV)

**Problema (Clark, seção 6.8):** a vol estocástica pura é **sticky delta** (o smile anda com o spot) e a vol local pura é **sticky strike**. Nenhuma das duas descreve o mercado de FX, que fica entre elas.[^clark2011]

**Solução:** um modelo com as duas partes:
```
dS = (r_d − r_f) S dt + A(S,t) √v S dW₁
dv = κ(θ − v) dt + ξ √v dW₂
```
- A parte estocástica (Heston, muitas vezes com a vol da vol **reduzida** por um fator de mistura) dá a dinâmica.
- O fator local `A(S,t)` é calibrado para que as vanillas sejam fitadas **exatamente**.

## O "mix"
- **100% SV:** o máximo de vol da vol; o smile forward é forte.
- **100% LV:** sem vol da vol; o smile forward é achatado.
- O mix é calibrado a preços de **exóticos líquidos** (one-touch e double-no-touch). Clark mostra que os double-no-touch de ~10% de valor teórico são os mais sensíveis a esse ajuste.[^clark2011] Veja [Barreiras dependem do mix](../regras/risco-de-modelo/barreiras-dependem-do-mix-lv-sv.md).

## Calibração
1. Calibre o Heston às vanillas (ou fixe parâmetros) e reduza a vol da vol pelo fator de mistura.
2. Calibre `A(S,t)` por **indução para frente**: resolva a equação de Fokker-Planck 2D passo a passo no tempo, ajustando `A` para que a densidade marginal reproduza a vol local de Dupire. A condição é `A(S,t)² · E[v | S] = σ²_loc(S,t)`.
3. Precifique por PDE 2D ou Monte Carlo.

## Trade-offs
| Prós | Contras |
|---|---|
| fita vanillas e permite ajustar a dinâmica | calibração pesada (PDE 2D com indução para frente) |
| padrão da indústria para barreiras e touch em FX | o mix é um parâmetro "de mercado", que muda com o tempo e precisa de exóticos líquidos para ser calibrado |
| unifica o tratamento de vários exóticos | a condição de Feller pode continuar violada; esquemas numéricos precisam de cuidado |

Saltos (o modelo JLSV de Lipton e McGhee) melhoram as asas curtas, mas exigem resolver uma PIDE e mais parâmetros. Clark deixa esse caso de fora pela complexidade.

**Implementação:** não está no código da wiki, pela complexidade (exige PDE 2D com calibração por indução para frente). Os blocos que o compõem estão lá: [Heston](heston.md) e [vol local](volatilidade-local.md).

[^clark2011]: Clark (2011), seções 6.8 e 8.5.
