"""Valida as convenções locais das skills e os projetos do estúdio."""

import json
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


def main():
    skills_dir = ROOT / ".agents" / "skills"
    for name in sorted(SKILLS):
        check_skill(skills_dir / name)
        print(f"OK {name}")

    projects = sorted(path for path in (ROOT / "projects").iterdir() if path.is_dir())
    for project in projects:
        for filename in ("BRIEF.md", "DECISIONS.md"):
            document = project / filename
            if not document.is_file() or not document.read_text(encoding="utf-8").strip():
                raise ValueError(f"Documento obrigatório ausente ou vazio: {document.relative_to(ROOT)}")

    svg = ElementTree.parse(ROOT / "templates" / "preview" / "study.svg").getroot()
    if svg.tag != "{http://www.w3.org/2000/svg}svg" or not svg.get("viewBox"):
        raise ValueError("A prancha precisa de um SVG com viewBox")
    print(f"OK {len(SKILLS)} skills, {len(projects)} projetos e SVG da prancha")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, ElementTree.ParseError) as error:
        print(error, file=sys.stderr)
        sys.exit(1)
