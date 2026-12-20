---
type: Trade Type
title: "Aplicação: comparar estratégias, gestores ou regimes"
description: "Decidir se uma estratégia é melhor que outra, ou se o desempenho difere entre regimes: teste pareado nas diferenças, ANOVA para vários grupos, testes de postos quando as caudas são grossas."
tags: [comparacao, teste-pareado, anova, postos, aplicacao]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Aplicação: comparar estratégias, gestores ou regimes

**Escolha do teste:**
| Situação | Teste (Ross) |
|---|---|
| duas estratégias no **mesmo período** | t **pareado** nas diferenças diárias (8.4); ou postos com sinal (12.3) |
| dois períodos diferentes (antes e depois de uma mudança) | t de duas amostras (8.4) ou soma de postos (12.4) |
| várias estratégias ou vários regimes | ANOVA (cap. 10) |
| volatilidade de dois períodos | F (8.5), sensível a não normalidade |

**Por que parear:** duas estratégias de ações têm retornos correlacionados com o mercado. A variância da diferença, `σ₁² + σ₂² − 2ρσ₁σ₂`, é muito menor que a soma, e o teste fica muito mais poderoso. Tratar as amostras como independentes desperdiça essa informação.[^ross]

**Cuidados:** comparar Sharpes exige o erro-padrão da diferença de Sharpes (Jobson-Korkie, com a correção de Memmel), que também depende da correlação; com caudas grossas, use bootstrap pareado (reamostrar os mesmos dias para as duas).

[^ross]: Ross (2009), seções 8.4, 12.3–12.4 e cap. 10.

## Regras que usam este trade

<!-- regras:auto -->
* [Calcule o poder antes de testar: um Sharpe de 0,5 precisa de ~25 anos](../regras/inferencia/calcule-o-poder-antes-de-testar.md) - Para distinguir de zero um Sharpe anual de 0,5 com 5% de significância e 80% de poder são precisos cerca de 25 anos de dados. Saiba antes quanto dado é preciso para que o teste diga alguma coisa.
* [Com caudas grossas, confirme com testes não paramétricos ou bootstrap](../regras/inferencia/use-testes-robustos-com-caudas-grossas.md) - Um ou dois dias extremos podem dominar a média e o desvio. Confirme o resultado do teste t com o teste do sinal, o de postos ou o bootstrap, que não dependem da normalidade.
* [Corrija o erro-padrão para autocorrelação e volatilidade variável](../regras/inferencia/corrija-o-erro-padrao-para-dependencia.md) - As fórmulas de livro supõem observações independentes. Retornos de estratégias, sobretudo com posições que se sobrepõem, têm autocorrelação e volatilidade em grupos. Use Newey-West ou bootstrap em blocos.
* [Espere regressão à média nos extremos](../regras/modelagem/espere-regressao-a-media.md) - O gestor do ano, o fundo campeão e o beta mais alto tendem a ficar menos extremos na medição seguinte, porque parte do resultado era ruído. Desconte os extremos antes de decidir.
* [O p-valor não é a probabilidade de a estratégia ser falsa](../regras/inferencia/p-valor-nao-e-probabilidade-da-hipotese.md) - O p-valor é a chance de um resultado tão bom se a estratégia não tivesse valor. A probabilidade de a estratégia ter valor depende também de quão raras são as boas ideias e de quantas foram testadas.
* [O retorno médio se estima mal; a volatilidade, bem](../regras/inferencia/retorno-medio-se-estima-mal.md) - O erro-padrão da média é σ/√T em anos: com 20% de volatilidade, mesmo 25 anos deixam ±4% ao ano de incerteza. A volatilidade se estima com precisão usando dados de alta frequência. Planeje com isso.
<!-- /regras:auto -->
