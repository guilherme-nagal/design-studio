"""Gera SVGs editáveis, vetores em curvas, PNGs e PDF do carrossel."""
from concurrent.futures import ThreadPoolExecutor
from html import escape
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree
import json
import os
import subprocess

SOURCE = Path(__file__).resolve().parent
ROOT = SOURCE.parent
TOKENS = json.loads((ROOT / 'tokens.json').read_text())
INK, PAPER, PINK, PLUM = TOKENS['color'].values()
NAME = 'Data 10K Next Stage'
MATRIX = ElementTree.parse(SOURCE / 'matriz-mestre.svg').getroot()
GLYPHS = [(int(element.attrib['transform'].split()[0][10:]), element.attrib['d'])
          for element in MATRIX.findall('{*}path')]
ZERO = ElementTree.parse(SOURCE / 'zero-mestre.svg').find('.//{*}path').attrib['d']
# Ajustes ópticos por par, em unidades do desenho original.
KERN = (0, -2, -4, -7, -6, -2, -1)


def rect(x, y, w, h, fill):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>'


def tag(x, y, size, value, fill=INK, weight=600, tracking=0, family='Sora', anchor='start'):
    return (f'<text x="{x}" y="{y}" fill="{fill}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" letter-spacing="{tracking}" text-anchor="{anchor}">{escape(value)}</text>')


def group(x, y, scale, body):
    return f'<g transform="translate({x} {y}) scale({scale})">{body}</g>'


def mark(x, y, scale, fill):
    return group(x, y, scale, f'<path fill="{fill}" fill-rule="evenodd" d="{ZERO}"/>')


def lettering(fill):
    return ''.join(f'<path transform="translate({x+offset-12} 0)" d="{d}" fill="{fill}" fill-rule="evenodd"/>'
                   for (x, d), offset in zip(GLYPHS, KERN))


def signature(layout, fill, detail):
    if layout == 'vertical':
        return (mark(160, 8, 1.45, fill)
                + group(17, 183, .87, lettering(fill))
                + tag(232, 296, 29, 'NEXT STAGE', fill, 650, 3.2, anchor='middle'))
    if layout == 'horizontal':
        return (group(15, 15, 1, lettering(fill)) + rect(15, 119, 226, 3, detail)
                + tag(519, 130, 30, 'NEXT STAGE', fill, 650, 2.6, anchor='end'))
    return mark(6, 6, 1, fill)


def grid(w, h, fill, step=45):
    return (f'<path d="{ " ".join(f"M{x} 0V{h}" for x in range(0,w+1,step))} '
            f'{ " ".join(f"M0 {y}H{w}" for y in range(0,h+1,step))}" '
            f'fill="none" stroke="{fill}" stroke-width="1" opacity=".25"/>')


def plano(x, y, w, h, fill):
    return f'<path d="M{x+w*.73} {y}H{x+w}V{y+h}H{x}Z" fill="{fill}"/>'


def brand_assets():
    for layout, w, h in [('horizontal', 535, 151), ('vertical', 464, 320), ('simbolo', 112, 112)]:
        for tone, ink, accent in [
            ('claro', INK, PLUM), ('escuro', PAPER, PINK), ('preto', '#000000', '#000000'), ('branco', '#FFFFFF', '#FFFFFF')
        ]:
            yield f'{layout}-{tone}', w, h, signature(layout, ink, accent), 1600 if layout != 'simbolo' else 512
    for key, size in [('avatar', 400), ('tally-logo', 200)]:
        yield key, size, size, rect(0, 0, size, size, INK) + mark(size*.22, size*.22, size*.0056, PAPER), size
    yield 'favicon', 100, 100, rect(0, 0, 100, 100, INK) + mark(4, 4, .92, PAPER), 48
    yield 'grafismo-grade', 720, 450, rect(0, 0, 720, 450, PAPER) + grid(720, 450, PLUM), 720
    yield 'grafismo-plano', 720, 450, rect(0, 0, 720, 450, PAPER) + plano(120, 0, 600, 450, PINK), 720


def banner(personal):
    w, h = (1584, 396) if personal else (1512, 256)
    body = rect(0, 0, w, h, PAPER) + plano(w-380, 0, 380, h, PINK)
    if personal:
        body += mark(480, 125, 1.50, INK)
        body += tag(654, 177, 54, 'Seu próximo passo', weight=690, tracking=-2)
        body += tag(654, 233, 54, 'em dados.', weight=690, tracking=-2)
        body += tag(656, 286, 32, 'Educação e mentoria em dados', PLUM, 590, family='Inter')
    else:
        body += mark(429, 69, 1.18, INK)
        body += tag(563, 117, 49, 'Educação e mentoria', weight=690, tracking=-1.8)
        body += tag(563, 169, 49, 'em dados.', weight=690, tracking=-1.8)
    return f'linkedin-{"perfil" if personal else "empresa"}', w, h, body, w


def social(title, lines, detail, key, *, dark=False, action='', diagram=False, page=None):
    w, h = 1080, 1350
    fg, bg, aux = (PAPER, INK, PINK) if dark else (INK, PAPER, PLUM)
    body = rect(0, 0, w, h, bg) + group(76, 64, .59, signature('horizontal', fg, aux))
    body += rect(76, 225, 928, 2, aux) + tag(76, 311, 25, title.upper(), aux, 700, 3)
    for i, line in enumerate(lines):
        body += tag(70, 442+i*100, 94, line, fg, 680, -5)
    if diagram:
        body += rect(76, 735, 928, 306, PINK)
        for i, (term, caption) in enumerate([('Pergunta', 'O que decidir?'), ('Evidência', 'O que sustenta?'), ('Ação', 'O que testar?')]):
            x = 110+i*304
            body += tag(x, 813, 23, f'0{i+1}', INK, 700, 2, 'Inter')
            body += tag(x, 883, 37, term, INK, 700, -1)
            body += tag(x, 935, 27, caption, INK, 500, family='Inter')
            if i < 2:
                body += rect(x+269, 795, 2, 175, PLUM)
        start = 1130
    else:
        body += rect(76, 782, 90, 4, aux)
        start = 864
    body += ''.join(tag(76, start+i*48, 35, line, fg, 480, family='Inter') for i, line in enumerate(detail))
    if action:
        body += rect(76, 1106, 590, 92, PINK) + tag(103, 1165, 35, action, INK, 685, -1)
    if page:
        index, sample = page
        body += rect(76, 1050, 928, 122, PINK)
        body += tag(105, 1096, 22, 'CASO · ABANDONO NO CADASTRO', INK, 680, 2, 'Inter')
        body += tag(105, 1143, 32, sample, INK, 620, -0.7, 'Inter')
        body += tag(1004, 1306, 24, f'{index:02d} / 05', aux, 650, anchor='end')
    body += rect(76, 1257, 928, 2, aux)
    body += tag(76, 1306, 22, 'Educação e mentoria em dados', aux, 620, family='Inter')
    return key, w, h, body, w


CAROUSEL = [
    ('Portfólio em dados', ['Um caso que', 'mostra como', 'você pensa.'], ['Da pergunta à decisão em três etapas.']),
    ('01 · Pergunta', ['Comece pela', 'decisão.'], ['Qual decisão sua análise pode orientar?', 'Exemplo: priorizar a ação em um grupo', 'com maior abandono no cadastro.']),
    ('02 · Evidência', ['Dê contexto', 'à métrica.'], ['Compare grupos no mesmo período.', 'Registre tamanho da amostra e limites', 'antes de interpretar o resultado.']),
    ('03 · Ação', ['Proponha', 'um teste.'], ['Indique uma mudança e a métrica', 'que sinalizaria melhora no cadastro.']),
    ('Síntese', ['Feche o', 'raciocínio.'], ['Explique o que você faria agora', 'e o que ainda precisa investigar.']),
]


def channel_assets():
    yield banner(True)
    yield banner(False)
    yield social('Portfólio em dados', ['A pergunta', 'vem antes', 'do gráfico.'],
                 ['Use as três etapas para estruturar', 'o próximo projeto do seu portfólio.'], 'post-educacional', diagram=True)
    yield social('Mentoria em dados', ['Planeje sua', 'evolução', 'em dados.'],
                 ['Educação e mentoria para orientar', 'escolhas de estudo e carreira.'], 'post-mentoria', dark=True, action='Conheça a lista de espera')
    yield social('Lista de espera', ['Seu próximo', 'passo em', 'dados.'],
                 ['Receba novidades sobre a proposta', 'e a abertura das inscrições.'], 'post-lista', action='Entre na lista de espera')
    samples = (
        'Em que etapa as pessoas deixam o cadastro?',
        'Decisão: qual etapa deve ser investigada primeiro?',
        'Evidência: taxa por etapa e número de sessões.',
        'Teste: simplificar um campo e medir conclusão.',
        'Próximo passo: registrar a hipótese e como medi-la.',
    )
    for i, ((title, lines, detail), sample) in enumerate(zip(CAROUSEL, samples), 1):
        yield social(title, lines, detail, f'carrossel-{i:02d}', dark=i in (1,5), page=(i, sample))
    w, h = 1500, 420
    yield 'tally-capa', w, h, (rect(0, 0, w, h, PAPER) + plano(800, 0, 700, h, PINK)
                               + group(517, 120, .87, signature('horizontal', INK, PLUM))), w


def export(asset, env):
    key, w, h, body, pixels = asset
    src, svg, png = (ROOT / folder / f'{key}.{ext}' for folder, ext in (('source','svg'),('svg','svg'),('png','png')))
    src.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
                   f'<title>{NAME} · {key}</title>{body}</svg>\n', encoding='utf-8')
    subprocess.run(['inkscape', str(src), '--export-text-to-path', '--export-plain-svg', f'--export-filename={svg}'], env=env, check=True)
    subprocess.run(['inkscape', str(svg), f'--export-width={pixels}', f'--export-filename={png}'], env=env, check=True)


def main():
    with TemporaryDirectory(prefix='matriz-10k-') as temporary:
        cache = Path(temporary)
        config = cache / 'fonts.conf'
        config.write_text(f'<fontconfig><include>/etc/fonts/fonts.conf</include><dir>{ROOT/"fonts"}</dir>'
                          f'<cachedir>{cache/"font-cache"}</cachedir></fontconfig>')
        env = dict(os.environ, FONTCONFIG_FILE=str(config), INKSCAPE_PROFILE_DIR=temporary)
        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(lambda asset: export(asset, env), [*brand_assets(), *channel_assets()]))
        for size in (16, 32):
            subprocess.run(['inkscape', str(ROOT/'svg/favicon.svg'), f'--export-width={size}',
                            f'--export-filename={ROOT/f"png/favicon-{size}.png"}'], env=env, check=True)
        pages = []
        for i in range(1, 6):
            page = cache / f'carrossel-{i:02d}.pdf'
            pages.append(page)
            subprocess.run(['inkscape', str(SOURCE/page.with_suffix('.svg').name),
                            f'--export-filename={page}'], env=env, check=True)
        subprocess.run(['pdfunite', *pages, ROOT/'carrossel-linkedin.pdf'], check=True)
    css = ':root {\n'
    for key, value in TOKENS['color'].items():
        css += f'  --{key}: {value};\n'
    for key, value in TOKENS['space'].items():
        css += f'  --s{key}: {value};\n'
    css += '''  --display: Sora, system-ui, sans-serif;
  --body: Inter, system-ui, sans-serif;
}\n'''
    (ROOT/'tokens.css').write_text(css)


if __name__ == '__main__':
    main()
