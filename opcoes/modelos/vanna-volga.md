---
type: Concept
title: "Vanna-volga (a regra de bolso dos traders de FX)"
description: "Ajusta o preço Black-Scholes somando o custo de hedgear o vega, a vanna e a volga com três opções líquidas (25Δ put, ATM, 25Δ call). Serve para interpolar o smile e, com cuidado, para exóticos."
tags: [modelos, vanna-volga, fx, smile, exoticos, regra-de-bolso]
sources:
  - id: wystup2006
    resource: ../fontes/wystup-2006-fx-options-structured-products.md
  - id: classicos
    resource: ../fontes/artigos-classicos-de-modelos.md
  - id: clark2011
    resource: ../fontes/clark-2011-fx-option-pricing.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Vanna-volga

**Ideia (Wystup, seção 3.1):** em FX, delta e vega são os riscos que importam. O delta se hedgeia com spot. O vega se hedgeia com outras opções, mas um book vega-neutro ainda sofre com **vanna** (o vega muda com o spot) e **volga** (o vega muda com a vol). O custo de neutralizar vanna e volga com instrumentos líquidos é somado ao preço Black-Scholes: é o "overhedge".[^wystup2006]

## Versão de Wystup (exóticos)
`Preço = BS(σ_ATM) + p × [custo da vanna + custo da volga]`
- Custo da vanna = (vanna do exótico / vanna do RR) × valor de mercado do risk reversal.
- Custo da volga = (volga do exótico / volga do BF) × valor de mercado do butterfly.
- `p ∈ [0,1]` costuma ser a **probabilidade de não tocar** a barreira: se a opção morre, o hedge deixa de ser necessário. Com `p = 1`, os double-no-touch ficam caros demais.

**Observações do autor:** o ajuste é linear no RR, no BF e no vega ATM. A aproximação de 1ª ordem é tão boa quanto a exata. O delta de 25% é escolhido só pela liquidez. E o método **assume** que o RR não tem volga e o BF não tem vanna, o que não é exato. Por isso, segundo Wystup, ele exige muito cuidado e vai acumulando exceções.[^wystup2006]

## Versão de Castagna e Mercurio (smile de vanillas)
Para uma vanilla de strike K, ache pesos `w₁, w₂, w₃` nas três opções-pilar (25Δ put, ATM e 25Δ call) que repliquem vega, vanna e volga da opção, todas avaliadas à vol ATM:

`Preço(K) = BS(K, σ_ATM) + Σ wᵢ · [Mercado(Kᵢ) − BS(Kᵢ, σ_ATM)]`

- **Reproduz exatamente** os três pilares e gera um smile liso e plausível entre eles.
- Extrapolação nas asas (10Δ e além) pode ficar ruim; muitas mesas usam os pilares de 10Δ também.

## Trade-offs
| Prós | Contras |
|---|---|
| rápido, intuitivo, usa só instrumentos líquidos | não é um modelo de dinâmica: não há processo estocástico por trás |
| consistente com as vanillas cotadas | pode gerar preços com arbitragem nas asas e em barreiras próximas ao spot |
| "fala a língua" da mesa (RR, BF, vega) | ajustes ad hoc (`p`, pesos) dependem do produto |

Hoje, o padrão para exóticos é o [LSV](lsv.md). O vanna-volga continua útil para interpolar o smile e como checagem rápida.

## Implementação
```python
from opcoes import vanna_volga_vol, smile_from_quotes, fx_strike_from_delta, fx_atm_dns_strike
vc, vp = smile_from_quotes(0.09, -0.015, 0.004)               # ATM, RR25, BF25
ks = [fx_strike_from_delta(-0.25, 1.10, 0.5, 0.04, 0.02, vp, -1),
      fx_atm_dns_strike(1.10, 0.5, 0.04, 0.02, 0.09),
      fx_strike_from_delta(0.25, 1.10, 0.5, 0.04, 0.02, vc, 1)]
vanna_volga_vol(1.12, 1.10, 0.5, 0.04, 0.02, ks, [vp, 0.09, vc])   # vol do smile em K=1.12
```
O teste confirma que os três pilares são reproduzidos com erro < 1e-8. Código em [`opcoes.py`](../codigo/opcoes.py).

[^wystup2006]: Wystup (2006), seção 3.1, "The traders' rule of thumb".
