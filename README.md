# Wiki de Trading

Base de conhecimento aberta com **regras de trading**, **tipos de trade** e **conceitos** extraídos de livros de mercado. As regras foram reescritas com outras palavras e organizadas para:

- 📓 **Obsidian:** abra a pasta como vault (links relativos e grafo).
- 🤖 **Agentes de IA:** formato [Open Knowledge Format (OKF) v0.3](https://github.com/open-knowledge-format/open-knowledge-format), Markdown com frontmatter YAML. Veja [AGENTS.md](AGENTS.md).

## Conteúdo
### [Macro trading](macro-trading/) (EM Fixed Income & FX)
| Fonte | Regras | Trades | Conceitos |
|---|---|---|---|
| Willer, Chandran & Lam (2020), *Trading Fixed Income and FX in Emerging Markets* | 65 | 32 | 13 |

Comece pelo [index.md](index.md).

## Aviso
Conteúdo educacional. **Não é recomendação de investimento.** Os resultados citados são backtests dos autores dos livros, em geral sem custos de transação. Os resumos não substituem a leitura das obras originais.

## Manutenção
```bash
pip install pyyaml
python scripts/gerar_indices.py   # refaz os índices e valida os links
```
