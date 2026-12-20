---
type: Concept
title: "Métodos numéricos: fórmula fechada, Fourier, árvores, PDE e Monte Carlo"
description: "Como calcular o preço quando não há fórmula: o que cada método faz bem, quanto custa e quando falha."
tags: [metodos-numericos, monte-carlo, pde, diferencas-finitas, fourier, arvore]
sources:
  - id: clark2011
    resource: ../fontes/clark-2011-fx-option-pricing.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Métodos numéricos

| Método | Bom para | Custo e convergência | Limitações |
|---|---|---|---|
| **Fórmula fechada** | vanillas BS, digitais, algumas barreiras contínuas | instantâneo | só modelos simples |
| **Fourier** (função característica) | vanillas em Heston, Bates, Lévy | uma integral por preço; rápido para calibrar | europeias apenas; cuidado com oscilações do integrando |
| **Árvore** binomial ou trinomial | americanas, ensino | O(n²); erro ~1/n, oscilante | dimensão alta fica inviável; smile exige árvores implícitas |
| **PDE / diferenças finitas** | americanas, barreiras, vol local, LSV (2D) | 1D rápido; 2D aceitável; erro O(Δt, Δx²) a O(Δt², Δx²) | 3+ fatores ficam caros; condições de contorno e grade importam |
| **Monte Carlo** | dependência de caminho, muitos ativos, LSV | erro ~1/√N (Clark 7.3.2); quasi-MC pode chegar perto de 1/N | americanas exigem Longstaff-Schwartz; gregas com ruído |

## Pontos de Clark (cap. 7)
- **Monte Carlo:** o erro cai com `1/√N`. Para dividir o erro por 2, são precisos 4× mais caminhos. Há um equilíbrio entre número de caminhos e de passos: passos grandes viesam o resultado com vol local, e muitos passos custam caro.[^clark2011]
- **Redução de variância:** antitéticas, variáveis de controle (por exemplo, usar o preço BS conhecido) e amostragem por importância.
- **PDE explícita** é simples, mas só é estável com `Δt ≲ Δx²/(σ²S²)` (condição de von Neumann). A **implícita** e a **Crank-Nicolson** são estáveis com passos maiores.
- **Grades não uniformes:** concentre pontos perto do strike e das barreiras. É isso que dá precisão a um custo baixo.
- **Calibração:** mínimos quadrados não lineares (Levenberg-Marquardt). Comece de bons chutes e use preços ponderados por vega.

## Implementação
```python
from opcoes import mc_european
preco, erro_padrao = mc_european(100, 100, 1, 0.05, 0, 0.2, paths=400_000)   # com antitéticas
```
O teste checa que o preço de Monte Carlo fica a menos de 4 erros-padrão do Black-Scholes. A árvore está em [binomial](binomial.md) e o Fourier em [Heston](heston.md). Código em [`opcoes.py`](../codigo/opcoes.py).

[^clark2011]: Clark (2011), cap. 7.
