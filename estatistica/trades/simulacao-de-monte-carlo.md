---
type: Trade Type
title: "Aplicação: simulação de Monte Carlo"
description: "Simular trajetórias de preços, carteiras ou estratégias para obter distribuições de P&L, preços de derivativos e probabilidades de ruína, com o número de simulações escolhido pela precisão desejada."
tags: [monte-carlo, simulacao, bootstrap, risco, aplicacao]
x-wiki-asset-class: [estatistica]
sources:
  - id: ross2009
    resource: ../fontes/ross-2009-probability-statistics.md
    title: "Ross (2009), Introduction to Probability and Statistics for Engineers and Scientists"
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-20"
---
# Aplicação: simulação de Monte Carlo

**Usos:**
- **Apreçamento:** média descontada do payoff sob a medida neutra ao risco ([opções](../../opcoes/modelos/metodos-numericos.md)).
- **Risco:** distribuição do P&L de uma carteira com opções em 10 dias (VaR, ES).
- **Estratégia:** distribuição de drawdowns e probabilidade de ruína, reamostrando retornos (bootstrap) ou simulando um modelo.
- **Testes:** distribuição de uma estatística sob H0 quando não há fórmula.

**Passos (Ross, cap. 15):**
1. Gerar uniformes e transformá-las (inversão, Box-Muller para normais).
2. Simular as trajetórias com o modelo escolhido.
3. Estimar a média e o **erro-padrão** `s/√n` das simulações.
4. Escolher n pela precisão: `n ≈ (1,96·s/h)²` para meia-largura h ([regra](../regras/monitoramento-e-simulacao/dimensione-o-numero-de-simulacoes.md)).[^ross]

**Redução de variância:** variáveis antitéticas, variáveis de controle e amostragem por importância reduzem o n necessário para a mesma precisão.

**O maior erro não é o de simulação:** é o do **modelo**. Simular com normais IID um ativo de caudas grossas dá uma distribuição de drawdowns otimista, por mais simulações que se rodem.

Implementação: `mc_runs_needed`, `bootstrap_ci`, `stationary_bootstrap_sample` em [`estatistica.py`](../codigo/estatistica.py).

[^ross]: Ross (2009), seções 15.2, 15.5–15.7.

## Regras que usam este trade

<!-- regras:auto -->
* [A diversificação é limitada pela correlação média](../regras/modelagem/diversificacao-e-limitada-pela-correlacao.md) - Com n posições de mesma volatilidade e correlação ρ, o risco da carteira tende a σ√ρ quando n cresce. Acrescentar posições correlacionadas quase não reduz risco; procure fontes independentes.
* [Dimensione o número de simulações pelo erro que você aceita](../regras/monitoramento-e-simulacao/dimensione-o-numero-de-simulacoes.md) - O erro de Monte Carlo cai com 1/√n: precisão 10 vezes maior custa 100 vezes mais simulações. Reporte sempre o erro-padrão da simulação e escolha n para que ele fique abaixo do que importa para a decisão.
* [No bootstrap de retornos, reamostre blocos](../regras/monitoramento-e-simulacao/bootstrap-preserve-a-dependencia.md) - O bootstrap comum embaralha os dias e destrói o agrupamento de volatilidade e a autocorrelação, subestimando drawdowns e o erro de estatísticas. Reamostre blocos de dias consecutivos.
* [Não suponha normalidade nas caudas](../regras/modelagem/nao-suponha-normalidade-nas-caudas.md) - A normal funciona no meio da distribuição e falha nas caudas: quedas de 5 desvios que a normal diz quase impossíveis acontecem algumas vezes por década. Meça risco de cauda com t de Student, dados históricos ou Chebyshev.
<!-- /regras:auto -->
