"""Regenera índices, listas cruzadas e valida a wiki (bundle OKF v0.3).

Uso:  python scripts/gerar_indices.py          (gera e valida)
      python scripts/gerar_indices.py --check  (só valida; exit 1 se houver erro)

O que faz:
  1. Lê o frontmatter YAML de todo .md (exceto index.md, log.md e arquivos sem `type`).
  2. Em cada página de trade (type: Trade Type), preenche o bloco
     <!-- regras:auto --> ... <!-- /regras:auto --> com as regras cujo
     `x-wiki-trade-types` contém o slug do trade. Os slugs valem dentro da
     seção (pasta de primeiro nível, ex.: macro-trading/), então seções
     diferentes podem ter trades com o mesmo nome.
  3. Em cada regra (type: Trading Rule), preenche o bloco
     <!-- trades:auto --> ... <!-- /trades:auto --> com links para os trades.
  4. Gera index.md em cada pasta com conceitos (formato OKF §8), preservando o
     frontmatter do index.md da raiz.
  5. Valida: `type` não vazio, slugs de trade existentes e links relativos que resolvem.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {"pdf", "scripts", "node_modules"}
RESERVED = {"index.md", "log.md"}
NON_CONCEPT = {"README.md", "AGENTS.md", "CLAUDE.md", "CONTRIBUTING.md", "LICENSE.md"}

SECTION_NAMES = {
    "macro-trading": "Macro trading (EM Fixed Income & FX)",
    "fontes": "Fontes",
    "regras": "Regras de trading",
    "trades": "Tipos de trade",
    "conceitos": "Conceitos",
    "macro-global": "Macro global (cap. 1-2)",
    "china": "China (cap. 3)",
    "emfx": "EMFX: estratégias sistemáticas (cap. 4)",
    "emfx-eventos": "EMFX: eventos (cap. 5)",
    "em-rates": "Juros EM: o ciclo (cap. 6)",
    "linkers": "Juros reais e linkers (cap. 7)",
    "em-rates-eventos": "Juros EM: eventos (cap. 8)",
    "em-credit": "Crédito EM (cap. 9)",
    "portfolio": "Portfólio, big data e ML (cap. 10-11)",
    "curva": "Curva de juros: evidência acadêmica e de bancos centrais",
    "opcoes": "Opções: volatilidade, modelos e estratégias",
    "modelos": "Modelos de apreçamento",
    "volatilidade": "Volatilidade: previsão e leitura",
    "estrategias": "Estratégias e gestão de risco",
    "skew": "Skew e smile",
    "risco-de-modelo": "Risco de modelo e exóticos",
    "fx": "Opções de câmbio (FX)",
    "renda-fixa": "Renda fixa: apreçamento, risco e gestão de carteira",
    "gestao-ativa": "Gestão ativa: timing e valor relativo",
    "risco": "Risco de taxa e de modelo",
    "credito": "Crédito",
    "derivativos-de-juros": "Derivativos de juros",
    "derivativos": "Derivativos (Hull): mercados, apreçamento, risco e XVA",
    "xva": "XVA: CVA, DVA, FVA, MVA e KVA",
    "hedge": "Hedge",
    "risco-de-mercado": "Risco de mercado (VaR, ES, replicação)",
    "licoes": "Lições de desastres com derivativos",
    "trading-quantitativo": "Trading quantitativo: estratégias sistemáticas, backtest e execução",
    "pesquisa-e-backtest": "Pesquisa, backtest e overfitting",
    "fatores": "Prêmios de fator (momentum, valor, carry, baixo risco)",
    "arbitragem-estatistica": "Arbitragem estatística e reversão à média",
    "execucao-e-risco": "Execução, custos e dimensionamento",
    "estatistica": "Estatística e probabilidade aplicadas a trading (Ross)",
    "inferencia": "Inferência: estimação e testes",
    "modelagem": "Modelagem: distribuições, regressão e carteiras",
    "monitoramento-e-simulacao": "Monitoramento e simulação",
}

REQUIRED = {  # campos obrigatórios por tipo (além de `type`)
    "Source": ["title", "description"],
    "Concept": ["title", "description", "sources"],
    "Trade Type": ["title", "description", "sources"],
    "Trading Rule": ["title", "description", "sources", "x-wiki-trade-types"],
}
FOOTREF_RE = re.compile(r"\[\^([^\]]+)\](?!:)")
FOOTDEF_RE = re.compile(r"^\[\^([^\]]+)\]:", re.M)

FM_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def is_skipped(p: Path) -> bool:
    rel = p.relative_to(ROOT)
    return any(part.startswith(".") or part in SKIP_DIRS for part in rel.parts)


def read_fm(p: Path) -> tuple[dict | None, str]:
    text = p.read_text(encoding="utf-8")
    m = FM_RE.match(text)
    if not m:
        return None, text
    return yaml.safe_load(m.group(1)) or {}, text


def concepts() -> dict[Path, dict]:
    out = {}
    for p in sorted(ROOT.rglob("*.md")):
        if is_skipped(p) or p.name in RESERVED or p.name in NON_CONCEPT:
            continue
        fm, _ = read_fm(p)
        if fm and fm.get("type"):
            out[p] = fm
    return out


def rel_link(src: Path, dst: Path) -> str:
    import os
    return Path(os.path.relpath(dst, src.parent)).as_posix()


def replace_block(text: str, tag: str, body: str) -> str:
    pat = re.compile(rf"<!-- {tag}:auto -->.*?<!-- /{tag}:auto -->", re.S)
    block = f"<!-- {tag}:auto -->\n{body}\n<!-- /{tag}:auto -->"
    if pat.search(text):
        return pat.sub(lambda _: block, text)
    return text


def section_of(p: Path) -> str:
    return p.relative_to(ROOT).parts[0]


def build_cross_links(cs: dict[Path, dict], errors: list[str]) -> None:
    trades = {(section_of(p), p.stem): p for p, fm in cs.items() if fm["type"] == "Trade Type"}
    rules = {p: fm for p, fm in cs.items() if fm["type"] == "Trading Rule"}
    by_trade: dict[tuple[str, str], list[Path]] = {k: [] for k in trades}
    for p, fm in rules.items():
        for slug in fm.get("x-wiki-trade-types") or []:
            key = (section_of(p), slug)
            if key not in trades:
                errors.append(f"{p.relative_to(ROOT)}: trade desconhecido '{slug}' na seção {key[0]}/")
                continue
            by_trade[key].append(p)
    for slug, tp in trades.items():
        lines = [
            f"* [{rules[r]['title']}]({rel_link(tp, r)}) - {rules[r].get('description', '')}"
            for r in sorted(by_trade[slug], key=lambda r: rules[r]["title"])
        ] or ["* (nenhuma regra ainda)"]
        text = tp.read_text(encoding="utf-8")
        tp.write_text(replace_block(text, "regras", "\n".join(lines)), encoding="utf-8", newline="\n")
    for rp, fm in rules.items():
        keys = [(section_of(rp), s) for s in (fm.get("x-wiki-trade-types") or [])]
        keys = [k for k in keys if k in trades]
        links = ", ".join(f"[{cs[trades[k]]['title']}]({rel_link(rp, trades[k])})" for k in keys)
        text = rp.read_text(encoding="utf-8")
        if "<!-- trades:auto -->" not in text:
            # insere antes da primeira definição de footnote, ou no fim
            m = re.search(r"^\[\^[^\]]+\]:", text, re.M)
            block = "## Tipos de trade\n\n<!-- trades:auto -->\n<!-- /trades:auto -->\n\n"
            text = text[: m.start()] + block + text[m.start():] if m else text.rstrip() + "\n\n" + block
        rp.write_text(replace_block(text, "trades", f"Tipos de trade: {links}"), encoding="utf-8", newline="\n")


def build_indexes(cs: dict[Path, dict]) -> None:
    dirs = {p.parent for p in cs}
    # garante que os ancestrais também ganhem index
    for d in list(dirs):
        while d != ROOT:
            d = d.parent
            dirs.add(d)
    for d in sorted(dirs):
        items = sorted((p for p in cs if p.parent == d), key=lambda p: cs[p]["title"])
        subdirs = sorted(s for s in dirs if s.parent == d)
        if d == ROOT:
            body = [ROOT_HEADER]
        else:
            body = [f"# {SECTION_NAMES.get(d.name, d.name)}", ""]
        for s in subdirs:
            n_concepts = sum(1 for p in cs if s in p.parents)
            plural = "página" if n_concepts == 1 else "páginas"
            body.append(f"* [{SECTION_NAMES.get(s.name, s.name)}]({s.name}/) - {n_concepts} {plural}")
        if subdirs and items:
            body.append("")
        for p in items:
            body.append(f"* [{cs[p]['title']}]({p.name}) - {cs[p].get('description', '')}")
        content = "\n".join(body).rstrip() + "\n"
        idx = d / "index.md"
        if d == ROOT and idx.exists():
            fm = FM_RE.match(idx.read_text(encoding="utf-8"))
            if fm:
                content = fm.group(0) + "\n" + content
        idx.write_text(content, encoding="utf-8", newline="\n")


ROOT_HEADER = """# Wiki de Trading

Base de conhecimento no formato [OKF](https://github.com/open-knowledge-format/open-knowledge-format) para Obsidian e agentes.
Comece por [AGENTS.md](AGENTS.md) (convenções) ou navegue abaixo.

# Seções
"""


def validate(cs: dict[Path, dict], errors: list[str]) -> None:
    for p in sorted(ROOT.rglob("*.md")):
        if is_skipped(p):
            continue
        text = p.read_text(encoding="utf-8")
        text = re.sub(r"```.*?```", "", text, flags=re.S)  # ignora código
        text = re.sub(r"`[^`\n]*`", "", text)
        for target in LINK_RE.findall(text):
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue
            t = target.split("#")[0]
            dest = (ROOT / t.lstrip("/")) if t.startswith("/") else (p.parent / t)
            if not dest.exists():
                errors.append(f"{p.relative_to(ROOT)}: link quebrado -> {target}")
    titles: dict[tuple[str, str], Path] = {}
    for p, fm in cs.items():
        rel = p.relative_to(ROOT)
        typ = str(fm.get("type", "")).strip()
        if not typ:
            errors.append(f"{rel}: frontmatter sem 'type'")
            continue
        for key in REQUIRED.get(typ, []):
            if not fm.get(key):
                errors.append(f"{rel}: campo obrigatório ausente '{key}'")
        # `resource` das fontes: caminhos relativos precisam existir
        for src in fm.get("sources") or []:
            res = str(src.get("resource", "")) if isinstance(src, dict) else ""
            if res and not re.match(r"^[a-z]+:", res) and not (p.parent / res).exists():
                errors.append(f"{rel}: sources.resource inexistente -> {res}")
        # notas de rodapé usadas precisam estar definidas
        body = re.sub(r"```.*?```", "", p.read_text(encoding="utf-8"), flags=re.S)
        undefined = set(FOOTREF_RE.findall(body)) - set(FOOTDEF_RE.findall(body))
        for ref in sorted(undefined):
            errors.append(f"{rel}: nota de rodapé sem definição [^{ref}]")
        # títulos duplicados dentro da mesma seção
        key = (section_of(p), str(fm.get("title", "")).strip().lower())
        if key[1] and key in titles:
            errors.append(f"{rel}: título duplicado com {titles[key].relative_to(ROOT)}")
        titles.setdefault(key, p)


def main() -> int:
    check_only = "--check" in sys.argv
    errors: list[str] = []
    cs = concepts()
    if not check_only:
        build_cross_links(cs, errors)
        build_indexes(cs)
    validate(cs, errors)
    counts: dict[str, int] = {}
    for fm in cs.values():
        counts[fm["type"]] = counts.get(fm["type"], 0) + 1
    print("Conceitos por tipo:", counts)
    for e in errors:
        print("ERRO:", e)
    print("OK" if not errors else f"{len(errors)} erro(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
