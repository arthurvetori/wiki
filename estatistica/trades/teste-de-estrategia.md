---
type: Trade Type
title: "Aplicação: testar se uma estratégia ganha dinheiro"
description: "Tratar o backtest como um teste de hipótese: H0 é retorno médio zero. Escolher o teste, corrigir o erro-padrão para dependência, olhar o poder e descontar as tentativas."
tags: [backtest, teste-t, p-valor, sharpe, aplicacao]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Aplicação: testar se uma estratégia ganha dinheiro

Nesta seção, as páginas de "tipos de trade" são **aplicações**: onde as ferramentas estatísticas entram no trabalho com mercados.

**Roteiro:**
1. **Hipóteses:** H0: retorno médio ≤ 0; H1: > 0 (o que se quer provar vai em H1, como em Ross 8.3f).[^ross]
2. **Estatística:** `t = √n·x̄/s`, que é o Sharpe por período vezes √n. Com retornos diários e 5 anos, n ≈ 1.260.
3. **Correções:** erro-padrão de Newey-West se houver autocorrelação ([regra](../regras/inferencia/corrija-o-erro-padrao-para-dependencia.md)); teste do sinal ou bootstrap se as caudas forem grossas ([regra](../regras/inferencia/use-testes-robustos-com-caudas-grossas.md)).
4. **Poder:** antes de testar, calcule quantos anos seriam precisos para detectar o Sharpe esperado ([regra](../regras/inferencia/calcule-o-poder-antes-de-testar.md)).
5. **Múltiplos testes:** se várias versões foram testadas, o p-valor da melhor não vale ([regra](../regras/inferencia/p-valor-nao-e-probabilidade-da-hipotese.md)); veja também o [Sharpe deflacionado](../../trading-quantitativo/conceitos/overfitting-e-multiplos-testes.md).

Implementação: `t_interval`, `newey_west_se`, `sign_test`, `years_to_detect_sharpe` em [`estatistica.py`](../codigo/estatistica.py).

[^ross]: Ross (2009), cap. 8.

## Regras que usam este trade

<!-- regras:auto -->
* [Calcule o poder antes de testar: um Sharpe de 0,5 precisa de ~25 anos](../regras/inferencia/calcule-o-poder-antes-de-testar.md) - Para distinguir de zero um Sharpe anual de 0,5 com 5% de significância e 80% de poder são precisos cerca de 25 anos de dados. Saiba antes quanto dado é preciso para que o teste diga alguma coisa.
* [Com caudas grossas, confirme com testes não paramétricos ou bootstrap](../regras/inferencia/use-testes-robustos-com-caudas-grossas.md) - Um ou dois dias extremos podem dominar a média e o desvio. Confirme o resultado do teste t com o teste do sinal, o de postos ou o bootstrap, que não dependem da normalidade.
* [Corrija o erro-padrão para autocorrelação e volatilidade variável](../regras/inferencia/corrija-o-erro-padrao-para-dependencia.md) - As fórmulas de livro supõem observações independentes. Retornos de estratégias, sobretudo com posições que se sobrepõem, têm autocorrelação e volatilidade em grupos. Use Newey-West ou bootstrap em blocos.
* [Dimensione o número de simulações pelo erro que você aceita](../regras/monitoramento-e-simulacao/dimensione-o-numero-de-simulacoes.md) - O erro de Monte Carlo cai com 1/√n: precisão 10 vezes maior custa 100 vezes mais simulações. Reporte sempre o erro-padrão da simulação e escolha n para que ele fique abaixo do que importa para a decisão.
* [No bootstrap de retornos, reamostre blocos](../regras/monitoramento-e-simulacao/bootstrap-preserve-a-dependencia.md) - O bootstrap comum embaralha os dias e destrói o agrupamento de volatilidade e a autocorrelação, subestimando drawdowns e o erro de estatísticas. Reamostre blocos de dias consecutivos.
* [O p-valor não é a probabilidade de a estratégia ser falsa](../regras/inferencia/p-valor-nao-e-probabilidade-da-hipotese.md) - O p-valor é a chance de um resultado tão bom se a estratégia não tivesse valor. A probabilidade de a estratégia ter valor depende também de quão raras são as boas ideias e de quantas foram testadas.
* [O retorno médio se estima mal; a volatilidade, bem](../regras/inferencia/retorno-medio-se-estima-mal.md) - O erro-padrão da média é σ/√T em anos: com 20% de volatilidade, mesmo 25 anos deixam ±4% ao ano de incerteza. A volatilidade se estima com precisão usando dados de alta frequência. Planeje com isso.
* [Teste o sinal por permutação](../regras/monitoramento-e-simulacao/teste-o-sinal-por-permutacao.md) - Embaralhe o sinal no tempo (ou entre ativos) muitas vezes e refaça o backtest. Se o resultado real não se destaca da distribuição embaralhada, o sinal não tem informação, por melhor que pareça.
<!-- /regras:auto -->
