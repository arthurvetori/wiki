# AGENTS.md: como usar e manter esta wiki

Este repositório é um **bundle [OKF v0.3](https://github.com/open-knowledge-format/open-knowledge-format)** (Open Knowledge Format): uma pasta de Markdown com frontmatter YAML. Ele funciona no **Obsidian** e é lido por **agentes de código ou de perguntas e respostas**.

## Para responder perguntas
1. Comece pelo [index.md](index.md) e desça pelos `index.md` de cada pasta. Cada linha traz título e descrição.
2. Para achar uma regra específica, procure no texto (grep) por `tags`, `x-wiki-asset-class` ou `x-wiki-trade-types` no frontmatter.
3. Cite a fonte: toda página tem `sources` e uma nota de rodapé `[^willer2020]` com a seção do livro.
4. Os números são **backtests dos autores** (sem custos, amostras pequenas). Apresente-os assim, não como garantia.

## Estrutura
A wiki é dividida em **seções** (pastas de primeiro nível). Hoje existe só `macro-trading/` (EM Fixed Income & FX). Seções novas seguem o mesmo layout por dentro:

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
x-wiki-asset-class: [emfx | em-rates | em-credit | em-local]
x-wiki-trade-types: [receiver, payer, ...]   # = nomes de arquivo em <seção>/trades/
x-wiki-book-section: "6.5"
sources: [{id, resource, title}]
generated: {by, at}           # quem gerou; `verified` é acrescentado quando um humano revisa
```
Chaves próprias usam o prefixo `x-wiki-` (convenção OKF de extensão).

## Regras de edição
- **Links:** use **links Markdown relativos** (`[texto](../../trades/receiver.md)`). O OKF não reconhece `[[wikilinks]]`. O Obsidian lê os dois (deixe "Use [[Wikilinks]]" desligado e o formato de link como "Relative path to file").
- `index.md` e `log.md` são reservados (sem frontmatter, exceto o `index.md` da raiz).
- Depois de criar ou editar páginas, rode `python scripts/gerar_indices.py`. Ele refaz os índices e as listas cruzadas entre trades e regras e valida os links (`--check` só valida).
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
