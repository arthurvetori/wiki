---
type: Trade Type
title: "Hedge de CVA"
description: "Gerir a CVA como um derivativo: hedgear a sensibilidade aos spreads de crédito das contrapartes com CDS (single-name ou índice) e a sensibilidade às variáveis de mercado das exposições com os instrumentos usuais."
tags: [cva, hedge, cds, gregas, xva]
x-wiki-asset-class: [xva]
sources:
  - id: hull2022
    resource: ../fontes/hull-2022-options-futures-derivatives.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Hedge de CVA

**Ideia (caps. 9 e 24):** a CVA de cada contraparte muda com as **variáveis de mercado** (que mexem na exposição) e com o **spread de crédito** da contraparte (que mexe nas probabilidades de default). Os bancos a gerem com **gregas** e **cenários** e compram proteção de **CDS** contra as contrapartes.[^hull2022]

**Na prática:**
- Contrapartes sem CDS líquido: use índices ou proxies, com risco de base.
- Hedgear o componente de mercado com CDS não funciona: é preciso hedgear também o **delta e o vega** da exposição.
- Hedges reconhecidos reduzem o **capital de CVA** (SA-CVA) e, portanto, o [KVA](../xva/kva.md).

Veja [CVA](../xva/cva.md).

## Regras que usam este trade

<!-- regras:auto -->
* [CVA é do portfólio com a contraparte, não da operação](../regras/xva/cva-e-do-portfolio-nao-do-trade.md) - Por causa do netting, a CVA (e a DVA) só faz sentido no netting set inteiro. Uma operação nova pode aumentar ou reduzir a CVA: cobre o efeito incremental, simulado sobre as trajetórias já guardadas.
* [Cuidado com o wrong-way risk: a exposição sobe quando o default fica mais provável](../regras/xva/cuidado-com-wrong-way-risk.md) - O cálculo padrão de CVA supõe independência entre exposição e default. Quando os dois são positivamente correlacionados (wrong-way), a CVA real é maior; ajuste o modelo, cobre mais ou evite a operação.
* [O DVA faz o banco 'ganhar' quando o seu crédito piora: separe-o do desempenho](../regras/xva/dva-ganha-com-a-propria-piora.md) - DVA aumenta quando o spread do próprio banco abre. Reconheça-o no preço (para fechar negócios), mas não o trate como lucro de gestão nem como capital, e saiba que é difícil de hedgear.
* [O KVA e o debate de Modigliani-Miller: cobre o capital, mas saiba o que está cobrando](../regras/xva/kva-e-o-debate-modigliani-miller.md) - Praticantes cobram o retorno exigido pelos acionistas (por exemplo, 15%) sobre o capital incremental. A teoria diz que mais capital torna o banco menos arriscado e baixa o custo marginal do capital. Use o KVA como alocação, não como verdade econômica.
* [Use probabilidades neutras ao risco no preço (CVA) e reais nos cenários (PFE, credit VaR)](../regras/xva/probabilidade-neutra-ao-risco-no-preco-real-no-cenario.md) - As probabilidades de default implícitas nos spreads são bem maiores que as históricas. Para apreçar CVA e CDS, use as neutras ao risco; para limites, PFE e credit VaR, as reais.
<!-- /regras:auto -->

[^hull2022]: Hull (2022).
