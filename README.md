# Wiki de Trading

Base de conhecimento aberta, em português, com **regras de trading**, **tipos de trade**, **conceitos** e **modelos de apreçamento** tirados de livros de mercado e de artigos acadêmicos e regulatórios. O texto foi reescrito com outras palavras e organizado para:

- 📓 **Obsidian:** abra a pasta como vault (links relativos e grafo).
- 🤖 **Agentes de IA:** formato [Open Knowledge Format (OKF) v0.3](https://github.com/open-knowledge-format/open-knowledge-format), Markdown com frontmatter YAML. Veja [AGENTS.md](AGENTS.md).

Comece pelo [index.md](index.md).

## Conteúdo

| Seção | Base principal | Fontes | Regras | Trades | Conceitos | Modelos |
|---|---|---|---|---|---|---|
| [Macro trading](macro-trading/) | Willer, Chandran & Lam (2020), *Trading Fixed Income and FX in Emerging Markets*, mais artigos sobre curva de juros e prêmio de prazo (ACM, Kim-Wright, Cochrane-Piazzesi, BIS, BCB...) | 24 | 74 | 33 | 20 | – |
| [Opções](opcoes/) | Natenberg (2015), Wystup (2006), Clark (2011) e artigos clássicos (Black-Scholes, Heston, SABR, Dupire) | 4 | 16 | 12 | 10 | 9 |
| [Renda fixa](renda-fixa/) | Martellini, Priaulet & Priaulet (2003), *Fixed-Income Securities* | 1 | 13 | 10 | 11 | 5 |
| [Derivativos](derivativos/) | Hull (2022), *Options, Futures, and Other Derivatives*, 11ª ed., com **XVA** (CVA, DVA, FVA, MVA, KVA) e documentos do BCBS e da ISDA | 2 | 14 | 8 | 12 + 7 XVA | 3 |
| [Trading quantitativo](trading-quantitativo/) | Artigos acadêmicos: momentum e tendência (Jegadeesh-Titman, Moskowitz-Ooi-Pedersen), valor, carry, baixo risco, qualidade, pares (Gatev et al.), stat arb (Avellaneda-Lee), market making (Avellaneda-Stoikov), overfitting (Harvey-Liu-Zhu, Bailey-López de Prado) e custos | 3 | 18 | 15 | 10 | – |
| [Estatística](estatistica/) | Ross (2009), *Introduction to Probability and Statistics for Engineers and Scientists*, 4ª ed., com aplicações a trading e referências de séries financeiras (Newey-West, bootstrap em blocos, regressão espúria) | 2 | 16 | 8 aplicações | 18 | – |

Cada regra traz: a regra, por que funciona, evidência, exemplos do livro e ressalvas, sempre com nota de rodapé citando a seção da fonte.

## Código
As seções de opções, renda fixa, derivativos, trading quantitativo e estatística têm implementações em Python, com testes. Em opções, renda fixa, derivativos e estatística, os testes reproduzem exemplos numéricos dos livros; em trading quantitativo, usam dados simulados com resposta conhecida:

| Arquivo | O que tem |
|---|---|
| [`opcoes/codigo/opcoes.py`](opcoes/codigo/opcoes.py) | Black-Scholes/Black-76, gregas, vol implícita, binomial, estimadores de vol, GARCH, convenções de delta de FX, vanna-volga, SABR, Heston, Dupire, Monte Carlo |
| [`renda-fixa/codigo/renda_fixa.py`](renda-fixa/codigo/renda_fixa.py) | Preço, yield, duration e convexidade, bootstrap, Nelson-Siegel/Svensson, PCA, CTD, Vasicek, CIR, árvore Ho-Lee, OAS, caps e swaptions, Merton, MBS |
| [`derivativos/codigo/derivativos.py`](derivativos/codigo/derivativos.py) | Forwards, hedge de mínima variância, VaR/ES, CDS, perfis de exposição (EE, PFE), CVA, FVA, MVA, SA-CCR, KVA |
| [`trading-quantitativo/codigo/quant.py`](trading-quantitativo/codigo/quant.py) | Sharpe, drawdown, Sharpe probabilístico e deflacionado, sinais de momentum e tendência, vol targeting, Kelly, meia-vida OU, pares, Avellaneda-Stoikov, Almgren-Chriss, impacto raiz quadrada |
| [`estatistica/codigo/estatistica.py`](estatistica/codigo/estatistica.py) | Chebyshev, Bayes, binomial, TCL, intervalos z e t, Newey-West, testes z, poder e tamanho de amostra, regressão com inferência, MQP, qui-quadrado, sinal, postos, sequências (runs), EWMA, CUSUM, bootstrap (IID e estacionário), permutação |

```bash
pip install numpy scipy pyyaml
python opcoes/codigo/test_opcoes.py
python renda-fixa/codigo/test_renda_fixa.py
python derivativos/codigo/test_derivativos.py
python trading-quantitativo/codigo/test_quant.py
python estatistica/codigo/test_estatistica.py
```

## Manutenção
```bash
python scripts/gerar_indices.py           # refaz os índices e as listas cruzadas, e valida
python scripts/gerar_indices.py --check   # só valida
```
A validação confere links relativos, slugs de trade, campos obrigatórios do frontmatter, fontes citadas e notas de rodapé. As convenções de edição estão em [AGENTS.md](AGENTS.md) e o histórico em [log.md](log.md).

## Aviso
- Conteúdo educacional. **Não é recomendação de investimento.**
- Os resultados citados são backtests ou exemplos dos autores, em geral sem custos de transação e com amostras pequenas.
- As páginas foram geradas com ajuda de IA a partir das obras e ainda não passaram por revisão humana (o campo `verified` marca as que passarem). Os resumos não substituem a leitura das obras originais, que não fazem parte deste repositório.
