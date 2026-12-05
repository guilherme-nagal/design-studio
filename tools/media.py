"""Renderiza SVGs e verifica propriedades de imagens com as ferramentas do sistema."""

import argparse
from pathlib import Path
import subprocess
import sys
from xml.etree import ElementTree

from validate import check_svg


def positive_integer(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("Informe um inteiro positivo.")
    return number


def render_svg(args):
    check_svg(args.source, require_view_box=False)
    if args.output.suffix.lower() != ".png":
        raise ValueError("A saída deve ter extensão .png.")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    command = [
        "inkscape", str(args.source.resolve()), "--export-area-page",
        "--export-type=png", "--export-background-opacity=0",
        f"--export-filename={args.output.resolve()}",
    ]
    if args.width:
        command.append(f"--export-width={args.width}")
    subprocess.run(command, check=True)
    print(f"PNG gerado em {args.output}")


def inspect_image(args):
    result = subprocess.run(
        ["magick", "identify", "-format", "%m\t%w\t%h\t%[channels]\t%[opaque]\n",
         str(args.source.resolve())],
        capture_output=True, text=True, check=True,
    )
    frames = result.stdout.splitlines()
    if not frames:
        raise ValueError("A imagem não contém quadros.")
    errors = []
    for index, frame in enumerate(frames, start=1):
        image_format, width, height, channels, opaque = frame.split("\t")
        transparency = "opaca" if opaque.lower() == "true" else "transparente"
        print(f"Quadro {index}: {image_format} {width} × {height}, {channels}, {transparency}")
        for label, expected, actual in (
            ("formato", args.format.upper() if args.format else None, image_format),
            ("largura", args.width, int(width)),
            ("altura", args.height, int(height)),
            ("transparência", args.transparency, transparency),
        ):
            if expected is not None and expected != actual:
                errors.append(f"Quadro {index}, {label}: esperado {expected}, encontrado {actual}.")
    if errors:
        raise ValueError("\n".join(errors))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    render = commands.add_parser("render-svg", help="Renderiza a página do SVG como PNG.")
    render.add_argument("source", type=Path)
    render.add_argument("output", type=Path)
    render.add_argument("--width", type=positive_integer, help="Largura em pixels, mantendo a proporção.")
    render.set_defaults(run=render_svg)

    inspect = commands.add_parser("inspect-image", help="Exibe e verifica propriedades de imagem.")
    inspect.add_argument("source", type=Path)
    inspect.add_argument("--format", help="Formato detectado, por exemplo PNG.")
    inspect.add_argument("--width", type=positive_integer)
    inspect.add_argument("--height", type=positive_integer)
    inspect.add_argument("--transparency", choices=("opaca", "transparente"))
    inspect.set_defaults(run=inspect_image)

    args = parser.parse_args()
    try:
        args.run(args)
    except (OSError, ValueError, ElementTree.ParseError, subprocess.CalledProcessError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
