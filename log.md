# Directory Update Log

## 2026-12-19

**Fontes externas: quantificação do prêmio de prazo** Foram criadas 12 páginas de fonte: Kim-Wright, Kim-Orphanides, BIS (Cohen, Hördahl e Xia), Bauer-Rudebusch-Wu, Crump-Eusepi-Moench, Cieslak-Povala, Ludvigson-Ng, Bauer-Hamilton, Wright, Abrahams et al., BCB (curva DI) e Chernov-Creal-Hördahl. Também foram criados 3 conceitos (como medir o prêmio de prazo, previsibilidade do excesso de retorno e prêmio de risco de inflação) e 4 regras em `regras/curva/`. O `term-premium` passou a apontar para esses conceitos. As fontes foram lidas por resumos e páginas oficiais. Ainda não houve revisão humana.

## 2026-12-19

**Fontes externas: curva de juros** Complemento ao livro de Willer com artigos acadêmicos, pesquisa de bancos centrais (Fed, Fed de NY, BIS) e material da CME. Foram criadas 11 páginas de fonte, a classe de regras `regras/curva/` (5 regras), o trade `butterfly` e 4 conceitos (nível, inclinação e curvatura; hipótese das expectativas; regimes da curva; curva e recessão). Também ganharam a seção "Outras fontes" as páginas `steepener`, `flattener`, `carry` e `term-premium`. Conteúdo gerado por `claude-code/claude-opus-5-5` a partir de resumos e páginas oficiais dos artigos, sem leitura integral de todos os PDFs. Ainda não foi revisado por humano.

## 2026-12-13

**Reorganização** `conceitos/`, `fontes/`, `regras/` e `trades/` foram movidos para a seção `macro-trading/`, abrindo espaço para outras seções. Os slugs de trade agora valem dentro de cada seção (`scripts/gerar_indices.py`).

## 2026-12-13

**Creation** Bundle criado. Ingestão completa de *Trading Fixed Income and FX in Emerging Markets* (Willer, Chandran & Lam, 2020): regras dos capítulos 1 a 11, organizadas por classe de ativo, mais as páginas de tipos de trade e de conceitos. Conteúdo gerado por `claude-code/claude-opus-5-5`, ainda não revisado por humano.
