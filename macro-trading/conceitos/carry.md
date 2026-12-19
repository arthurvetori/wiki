---
type: Concept
title: "Carry"
description: "O retorno de manter uma posição se os preços não mudarem: o diferencial de juros em FX, o spread em crédito e a diferença entre fixo e flutuante (mais o roll-down) em swaps."
tags: [carry, juros, roll-down]
sources:
  - id: willer2020
    resource: ../fontes/willer-2020-trading-fi-fx-em.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-13"
---

# Carry

**Definição:** o ganho (ou custo) de **manter** a posição com tudo o mais constante.
- **FX:** o diferencial de juros entre a moeda comprada e a vendida (implícito no forward ou NDF).
- **Crédito:** o spread sobre o ativo livre de risco.
- **Swaps:** a taxa fixa menos a flutuante esperada, mais o **roll-down** (o ganho ao "deslizar" pela curva).

**Lições do livro:** em EMFX, o carry simples contra o USD está "quebrado" desde 2011. Em crédito, ainda funciona. Em juros, **carry negativo não é motivo para evitar um receiver** (curva invertida = cortes à frente).

**Outras fontes:**
- Koijen, Moskowitz, Pedersen e Vrugt (2018) tratam o carry como característica universal: o retorno com preços constantes, medido antes e sem modelo. Ele prevê retornos em ações, títulos globais, commodities, Treasuries, crédito e opções. As estratégias de carry perdem juntas em recessões globais e crises de liquidez ([fonte](../fontes/koijen-et-al-2018-carry.md)).
- Em títulos, o carry é aproximadamente **inclinação mais roll-down**, e a falha da [hipótese das expectativas](hipotese-das-expectativas.md) é o motivo de ele pagar. Veja [Curva inclinada paga para ficar na ponta longa](../regras/curva/curva-inclinada-paga-ponta-longa.md) e [Carry, momentum e valor também funcionam na curva](../regras/curva/estilos-na-curva.md).
