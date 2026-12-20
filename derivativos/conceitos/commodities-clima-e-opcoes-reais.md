---
type: Concept
title: "Commodities, clima, seguros e opções reais"
description: "Derivativos de commodities modelam reversão à média, sazonalidade e saltos; os de clima e catástrofe não têm risco sistemático e se avaliam pelo valor esperado histórico; opções reais aplicam a avaliação neutra ao risco a projetos."
tags: [commodities, energia, clima, hdd, cdd, cat-bonds, opcoes-reais]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Commodities, clima, seguros e opções reais

## Commodities e energia (cap. 35)
Agrícolas, pecuária, metais e energia (petróleo, gás, eletricidade). Os modelos incorporam **reversão à média**, **sazonalidade** explícita e **saltos**. A eletricidade é o caso extremo: não é estocável e tem picos enormes.[^hull2022]

## Clima e seguros
- **HDD/CDD** (graus-dia de aquecimento e resfriamento) definem os payoffs dos derivativos de temperatura.
- **Derivativos de seguro** e **cat bonds** são alternativas ao resseguro para catástrofes.
- Como **não têm risco sistemático**, avaliam-se pelo payoff esperado com dados históricos, descontado à taxa livre de risco.

## Opções reais (cap. 36)
A avaliação neutra ao risco vale também para **projetos**: ajuste o crescimento de cada variável pelo seu preço de mercado do risco e desconte à taxa livre de risco. Ela permite valorar as opções embutidas nos projetos: adiar, expandir, abandonar. O livro aplica o método à Amazon.com em 1999 e a um projeto de extração de commodity.

[^hull2022]: Hull (2022), caps. 35 e 36.
