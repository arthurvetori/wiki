---
type: Concept
title: "Como construir a curva zero (bootstrapping, splines, Nelson-Siegel)"
description: "Zero-cupons quase não são negociados, então a curva zero precisa ser extraída de títulos com cupom. Métodos diretos (bootstrapping) são exatos mas frágeis; indiretos (splines, Nelson-Siegel-Svensson) são robustos mas podem ser mal especificados."
tags: [curva-zero, bootstrapping, nelson-siegel, svensson, splines, spread-de-credito]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Como construir a curva zero

**Problema:** o preço de cada título deve ser coerente com o dos outros (**apreçamento relativo**). Como há poucos zero-cupons negociados, é preciso extrair os fatores de desconto `B(0,t)` de títulos com cupom.[^martellini2003]

## Passo 0: escolher a cesta
Use títulos homogêneos em **liquidez e risco**. Tire os que têm opções embutidas, os muito ilíquidos e os "especiais" (CTD de futuros, benchmarks muito demandados), que distorcem a curva.

## Métodos

| Método | Como | Prós | Contras |
|---|---|---|---|
| **Bootstrapping (direto)** | resolve um fator de desconto por vez, do mais curto ao mais longo | exato; simples | precisa de um título por vencimento; **pouco robusto**: o ruído de um preço contamina todos os prazos seguintes; forwards serrilhadas |
| **Splines da função de desconto (indireto)** | polinômios ou exponenciais por trechos (curto, médio, longo), ajustados por mínimos quadrados nos preços | flexível; fita bem | muitos parâmetros; parâmetros sem interpretação; pode oscilar |
| **Modelo paramétrico das taxas** (Nelson-Siegel, Svensson) | forma funcional com parâmetros interpretáveis | poucos parâmetros com significado (nível, inclinação, curvatura); forwards lisas | menos flexível; **otimização difícil** (não convexa); risco de má especificação |

Para gestão de risco, os autores preferem modelar as **taxas zero** em vez da função de desconto: os parâmetros têm leitura mais clara e são menos numerosos. O custo é uma computação mais difícil e menos flexibilidade. Veja [Prefira métodos indiretos](../regras/risco/prefira-metodos-indiretos-de-curva.md).

## Nelson-Siegel (1987) e Svensson (1994)
`z(t) = β₀ + β₁·[(1−e^(−t/τ))/(t/τ)] + β₂·[(1−e^(−t/τ))/(t/τ) − e^(−t/τ)]`
- `β₀`: nível (a taxa longa); `β₀ + β₁`: a taxa curtíssima; `β₂`: a corcova; `τ`: onde fica a corcova.
- **Svensson** acrescenta uma segunda corcova (`β₃`, `τ₂`) para curvas com formato complexo.
- Os parâmetros são **fatores de risco**: as sensibilidades a eles viram durations de nível, inclinação e curvatura (veja [hedge por fatores](hedge-por-fatores.md)).

## Curvas de spread de crédito
Para uma classe de rating ou setor, há dois caminhos. No **método disjunto**, ajusta-se a curva sem risco e a curva com risco separadamente e subtrai-se uma da outra. No **método conjunto**, ajusta-se as duas de uma vez, modelando o spread. O conjunto dá curvas de spread mais lisas e estáveis.[^martellini2003]

## Implementação
```python
from renda_fixa import bootstrap_annual, fit_nelson_siegel, nelson_siegel, svensson
dfs = bootstrap_annual(coupons=[.03, .035, .04], prices=[100.1, 99.8, 99.5])
b0, b1, b2, tau = fit_nelson_siegel(prazos, taxas_zero)
```
Os testes verificam que o bootstrapping recupera exatamente uma curva conhecida e que o ajuste Nelson-Siegel recupera a curva com ruído. Código em [`renda_fixa.py`](../codigo/renda_fixa.py).

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), cap. 4.
