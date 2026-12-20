# AGENTS.md: como usar e manter esta wiki

Este repositório é um **bundle [OKF v0.3](https://github.com/open-knowledge-format/open-knowledge-format)** (Open Knowledge Format): uma pasta de Markdown com frontmatter YAML. Ele funciona no **Obsidian** e é lido por **agentes de código ou de perguntas e respostas**.

## Para responder perguntas
1. Comece pelo [index.md](index.md) e desça pelos `index.md` de cada pasta. Cada linha traz título e descrição.
2. Para achar uma regra específica, procure no texto (grep) por `tags`, `x-wiki-asset-class` ou `x-wiki-trade-types` no frontmatter.
3. Cite a fonte: toda página tem `sources` e uma nota de rodapé (por exemplo, `[^willer2020]`) com a seção do livro ou do artigo.
4. Os números são **backtests ou exemplos dos autores** (sem custos, amostras pequenas). Apresente-os assim, não como garantia.

## Estrutura
A wiki é dividida em **seções** (pastas de primeiro nível):
- `macro-trading/`: EM Fixed Income & FX (livro de Willer, mais artigos sobre curva de juros e prêmio de prazo).
- `opcoes/`: volatilidade, modelos e estratégias (Natenberg, Wystup e Clark).
- `renda-fixa/`: apreçamento, risco e gestão de carteira (Martellini, Priaulet e Priaulet).
- `derivativos/`: mercados, apreçamento, risco e **XVA** (Hull, 11ª ed.). Tem a pasta extra `xva/` (`type: Concept`) com CVA, DVA, FVA, MVA, KVA e exposição.
- `estatistica/`: probabilidade e estatística aplicadas a trading (Ross, 4ª ed.). Aqui os "tipos de trade" (`trades/`) são **aplicações** (testar uma estratégia, hedge por regressão, monitoramento, Monte Carlo...).
- `trading-quantitativo/`: estratégias sistemáticas (momentum, tendência, valor, carry, baixo risco, pares, stat arb, market making...), backtest, overfitting e execução, a partir de artigos acadêmicos.

`opcoes/`, `renda-fixa/` e `derivativos/` têm duas pastas extras: `modelos/` (`type: Concept`, um modelo de apreçamento por página, com trade-offs) e `codigo/` (implementações em Python com testes: `python <seção>/codigo/test_*.py`). `trading-quantitativo/` e `estatistica/` têm só `codigo/`.

Por dentro, cada seção segue este layout:

| Pasta (dentro da seção) | `type` | Conteúdo |
|---|---|---|
| `fontes/` | `Source` | Uma página por livro ou fonte, com metodologia e mapa dos capítulos |
| `regras/<classe>/` | `Trading Rule` | Uma regra por página: Regra, Por que funciona, Evidência, Exemplos do livro, Ressalvas |
| `trades/` | `Trade Type` | Mecânica de cada tipo de trade (receiver, steepener, carry trade...) e lista automática das regras que o usam |
| `conceitos/` | `Concept` | Definições (DV01, IR, regra de Taylor...) |

## Frontmatter
```yaml
type: Trading Rule            # obrigatório (OKF)
title: "..."                  # recomendado
description: "..."            # recomendado, 1 frase
tags: [...]
x-wiki-asset-class: [emfx | em-rates | em-credit | em-local]   # macro-trading; opcoes/: [opcoes-geral | opcoes-fx]; renda-fixa/: [renda-fixa]; derivativos/: [derivativos-geral | credito | xva]; trading-quantitativo/: [quant-acoes | quant-multiativos | quant-microestrutura]; estatistica/: [estatistica]
x-wiki-trade-types: [receiver, payer, ...]   # = nomes de arquivo em <seção>/trades/
x-wiki-book-section: "6.5"
sources: [{id, resource, title}]
generated: {by, at}           # quem gerou; `verified` é acrescentado quando um humano revisa
```
Chaves próprias usam o prefixo `x-wiki-` (convenção OKF de extensão).

## Regras de edição
- **Links:** use **links Markdown relativos** (`[texto](../../trades/receiver.md)`). O OKF não reconhece `[[wikilinks]]`. O Obsidian lê os dois (deixe "Use [[Wikilinks]]" desligado e o formato de link como "Relative path to file").
- `index.md` e `log.md` são reservados (sem frontmatter, exceto o `index.md` da raiz).
- Depois de criar ou editar páginas, rode `python scripts/gerar_indices.py`. Ele refaz os índices e as listas cruzadas entre trades e regras e valida a wiki (`--check` só valida). A validação confere links relativos, slugs de trade, campos obrigatórios por tipo, os `resource` das fontes, notas de rodapé sem definição e títulos duplicados na mesma seção.
- Registre as mudanças em `log.md` (o mais recente no topo, `## AAAA-MM-DD`).
- **Direitos autorais:** escreva com suas palavras. Não cole trechos longos dos livros. Os PDFs ficam em `pdf/`, que está no `.gitignore` e **nunca** deve ser publicado.
- Quando um humano revisar uma página, acrescente `verified: [{by: "human:<id>", at: "AAAA-MM-DD"}]`.

## Acrescentar um livro novo
1. Escolha a seção (ex.: `macro-trading/`) e crie `<seção>/fontes/<autor-ano-titulo>.md` (`type: Source`).
2. Ponha as regras em `<seção>/regras/<classe>/` com `sources[].id` próprio. Reaproveite os slugs de `<seção>/trades/` e crie novos só se precisar.
3. Rode o script e atualize o `log.md`.

## Criar uma seção nova
1. Crie a pasta na raiz (ex.: `opcoes/`) com as subpastas `fontes/`, `regras/`, `trades/` e `conceitos/` que precisar.
2. Acrescente o nome de exibição da pasta em `SECTION_NAMES`, em `scripts/gerar_indices.py`.
3. Os slugs de `x-wiki-trade-types` só valem dentro da própria seção. Para citar páginas de outra seção, use um link relativo.
