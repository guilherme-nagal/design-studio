"""Valida as convenções locais das skills e os projetos do estúdio."""

import argparse
import json
import math
from pathlib import Path
import re
import sys
from xml.etree import ElementTree


ROOT = Path(__file__).resolve().parents[1]
SKILLS = {
    "brand-strategy", "conversion-design", "copywriting", "creative-direction",
    "design-review", "graphic-design", "logo-design", "ui-ux-design", "visual-identity",
}


def check_skill(folder):
    source = folder / "SKILL.md"
    header = re.fullmatch(
        r'---\nname: ([a-z][a-z0-9]*(?:-[a-z0-9]+)*)\n'
        r'description: ("[^\n]+")\n---\n(.*)',
        source.read_text(encoding="utf-8"),
        re.DOTALL,
    )
    if not header:
        raise ValueError(f"{source.relative_to(ROOT)} tem frontmatter fora do formato local")
    name, encoded_description, body = header.groups()
    description = json.loads(encoded_description)
    if name != folder.name or len(name) > 64:
        raise ValueError(f"Nome incompatível com o diretório {folder.name}")
    if not description.strip() or len(description) > 1024 or re.search(r"[<>]", description):
        raise ValueError(f"Descrição inválida em {name}")
    if not body.strip() or "[TODO:" in body or "[TODO:" in description:
        raise ValueError(f"Instruções incompletas em {name}")
    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", body):
        if "://" not in target and not (folder / target.split("#", 1)[0]).exists():
            raise ValueError(f"Referência ausente em {name}: {target}")


def check_svg(path, *, require_view_box=True):
    svg = ElementTree.parse(path).getroot()
    if svg.tag != "{http://www.w3.org/2000/svg}svg":
        raise ValueError(f"Raiz SVG inválida em {path}")
    view_box = svg.get("viewBox", "").strip()
    if svg.get("viewBox") is None and not require_view_box:
        return
    try:
        values = [float(value) for value in re.split(r"\s*,\s*|\s+", view_box)]
    except ValueError:
        values = []
    if len(values) != 4 or not all(map(math.isfinite, values)) or min(values[2:]) <= 0:
        raise ValueError(f"viewBox inválido ou ausente em {path}")


def check_studio():
    skills_dir = ROOT / ".agents" / "skills"
    actual = {path.name for path in skills_dir.iterdir() if path.is_dir()}
    if actual != SKILLS:
        raise ValueError(f"Skills ausentes: {sorted(SKILLS - actual)}. Extras: {sorted(actual - SKILLS)}.")
    for name in sorted(SKILLS):
        check_skill(skills_dir / name)
        print(f"OK {name}")

    projects = sorted(path for path in (ROOT / "projects").iterdir() if path.is_dir())
    for project in projects:
        for filename in ("BRIEF.md", "DECISIONS.md"):
            document = project / filename
            if not document.is_file() or not document.read_text(encoding="utf-8").strip():
                raise ValueError(f"Documento obrigatório ausente ou vazio: {document.relative_to(ROOT)}")

    check_svg(ROOT / "templates" / "preview" / "study.svg")
    print(f"OK {len(SKILLS)} skills, {len(projects)} projetos e SVG da prancha")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--svg", type=Path, nargs="+", help="Valida a estrutura dos SVGs informados.")
    args = parser.parse_args()
    if args.svg:
        for path in args.svg:
            check_svg(path)
            print(f"OK {path}")
    else:
        check_studio()


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, ElementTree.ParseError) as error:
        print(error, file=sys.stderr)
        sys.exit(1)
