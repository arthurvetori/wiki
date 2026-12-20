---
type: Trade Type
title: "Cash-and-carry e basis de futuros de títulos"
description: "Comprar o título e vender o futuro (ou o contrário) quando o futuro está caro ou barato em relação ao título financiado no repo. O CTD e a opção de entrega definem o risco."
tags: [cash-and-carry, basis, ctd, repo-implicito, futuros]
x-wiki-asset-class: [renda-fixa]
sources:
  - id: martellini2003
    resource: ../fontes/martellini-2003-fixed-income-securities.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Cash-and-carry e basis de futuros de títulos

**Mecânica (cap. 11.6.3):**
- **Cash-and-carry:** compre o título (financiado em repo) e venda o futuro. Lucra se o **repo implícito** supera o custo de financiamento.
- **Reverse cash-and-carry:** venda o título (tomado emprestado) e compre o futuro, quando o futuro está barato.[^martellini2003]

**Basis:** preço do título − preço do futuro × fator de conversão. O basis bruto inclui o carry (cupom − financiamento) e o valor da **opção de entrega** do vendedor (escolher o CTD e o momento da entrega).

**Riscos:** troca do CTD quando as taxas mudam, aperto no repo do título (especialidade) e a diferença entre forward e futuro (ajuste diário). Veja [futuros e CTD](../conceitos/futuros-e-ctd.md).

## Regras que usam este trade

<!-- regras:auto -->
* [Hedge com futuro de título: dimensione pelo CTD e acompanhe a troca de CTD](../regras/derivativos-de-juros/hedge-com-futuro-acompanhe-o-ctd.md) - O futuro se comporta como o título mais barato de entregar, ajustado pelo fator de conversão. Calcule a quantidade de contratos pela $duration do CTD / CF e reveja quando o CTD muda.
<!-- /regras:auto -->

[^martellini2003]: Martellini, Priaulet & Priaulet (2003).
