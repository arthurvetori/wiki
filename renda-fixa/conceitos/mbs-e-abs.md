---
type: Concept
title: "MBS e ABS: securitização e risco de pré-pagamento"
description: "MBS repassam os fluxos de hipotecas; o pré-pagamento acelera quando os juros caem, gerando convexidade negativa e dependência de caminho. ABS usam outros ativos e dependem de reforço de crédito e de tranches."
tags: [mbs, abs, pre-pagamento, cpr, convexidade-negativa, tranches, cmo]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# MBS e ABS

## MBS (cap. 17)
**Tipos:**
- **Pass-through:** cotas do pool. O investidor recebe juros e principal pro rata.
- **CMO:** fluxos em **tranches** sequenciais. O principal, inclusive os pré-pagamentos, vai primeiro para a tranche 1, depois para a 2, e assim por diante. O risco de pré-pagamento é redistribuído.
- **Stripped MBS:** **IO** (só juros) e **PO** (só principal). Pré-pagamento rápido **valoriza o PO** e **destrói o IO**.

**Pré-pagamento:** vem de venda do imóvel, refinanciamento ou default. Ele aumenta quando os juros **caem**, justamente quando reinvestir é pior. Isso dá ao MBS **convexidade negativa**, como a de um callable.[^martellini2003]

**Medidas:**
- **CPR** (taxa anual de pré-pagamento) e **SMM** (mensal): `SMM = 1 − (1 − CPR)^(1/12)`.
- **WAL** (vida média ponderada): cai quando o CPR sobe.

**Apreçamento:** Monte Carlo de trajetórias de juros mais um modelo de pré-pagamento. O pool tem **burnout**: os mais ágeis refinanciam primeiro, e a taxa de refinanciamento cai com o tempo. Por isso o preço depende do **caminho** dos juros, não só do nível atual. Veja [MBS: modele o caminho](../regras/risco/mbs-modele-o-caminho.md).

## ABS (cap. 18)
- **Lastro:** empréstimos de carro, cartões, crédito estudantil, leasing, recebíveis.
- **Proteção:** têm **prioridade** sobre os ativos segregados num veículo (trust) e **reforço de crédito** (subordinação, sobrecolateralização, reservas).
- **Cotação:** em spread usando a WAL. A liquidez é parecida com a de corporates IG, segundo o livro (bid/ask de 2–15 bp).
- **Pré-pagamento:** os ABS estão bem menos expostos que os MBS.
- **Cat bonds:** transferem risco de catástrofe ao mercado.

## Implementação
```python
from renda_fixa import passthrough_cashflows, weighted_average_life, smm_from_cpr
fluxos = passthrough_cashflows(balance=1e6, wac=0.06, months=360, cpr=0.08)
weighted_average_life(fluxos)
```
O teste mostra a WAL caindo com o CPR. Código em [`renda_fixa.py`](../codigo/renda_fixa.py).

[^martellini2003]: Martellini, Priaulet & Priaulet (2003), caps. 17 e 18.
