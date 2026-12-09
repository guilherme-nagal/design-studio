"""Gera a segunda rodada sem regenerar os ativos da primeira."""
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal, ROUND_HALF_UP
from html import escape
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import os
import subprocess

from conceitos import CONCEITOS

SRC = Path(__file__).resolve().parent
ROOT = SRC.parents[1]
OUT = ROOT / 'exports' / 'rodada-2'
NOME = 'Data 10K Next Stage'
PESOS = (25, 20, 20, 15, 10, 10)

# Letras construídas na mesma grade, com cortes compartilhados pelo A, zero e K.
LETRAS = {
    'D': (76, 'M0 0H50L67 17V55L50 72H0ZM15 14V58H44L52 50V22L44 14Z'),
    'A': (76, 'M0 72L26 0H44L70 72H54L47 53H22L15 72ZM27 40H42L35 19Z'),
    'T': (72, 'M0 0H64V14H40V72H24V14H0Z'),
    '1': (48, 'M0 18L19 0H36V72H20V19L0 34Z'),
    '0': (74, 'M10 0H54L65 11V61L54 72H10L0 61V11ZM15 14V47L48 14ZM50 25L17 58H50Z'),
    'K': (75, 'M0 0H15V33L48 0H69L37 33L71 72H50L26 44L15 55V72H0Z'),
    ' ': (16, ''),
}


def svg(w, h, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<title>{escape(title)}</title>{body}</svg>\n')


def group(x, y, scale, body):
    return f'<g transform="translate({x} {y}) scale({scale})">{body}</g>'


def rect(x, y, w, h, fill):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>'


def label(c, x, y, value, size, fill, weight=700, spacing=0):
    return (f'<text x="{x}" y="{y}" font-family="{c["fonte"]}" font-size="{size}" '
            f'font-weight="{weight}" letter-spacing="{spacing}" fill="{fill}">{escape(value)}</text>')


def mark(c, x, y, scale, fill, accent):
    return group(x, y, scale, c['marca'].replace('"P"', f'"{fill}"').replace('"A"', f'"{accent}"'))


def signature(c, ink, accent):
    def t(x, y, value, size, weight=700, spacing=0):
        return label(c, x, y, value, size, ink, weight, spacing)

    key = c['id']
    if key == 'limiar':
        return mark(c, 12, 13, 1.25, ink, accent) + t(160, 56, 'DATA 10K', 26, 650, 4) + t(155, 117, 'Next Stage', 64, 700, -2)
    if key == 'trama':
        return mark(c, 10, 8, 1.32, ink, accent) + t(167, 66, 'Data 10K', 54, 800, -2) + t(167, 119, 'Next Stage', 54, 500, -2)
    if key == 'estratos':
        return mark(c, 11, 23, .93, ink, accent) + t(122, 86, 'Data 10K', 40, 750, -1.5) + rect(310, 50, 3, 48, accent) + t(328, 86, 'Next Stage', 38, 540, -1.5)
    if key == 'matriz':
        x = 12
        outlines = ''
        for char in 'DATA 10K':
            advance, outline = LETRAS[char]
            if outline:
                outlines += f'<path transform="translate({x} 8)" fill="{ink}" fill-rule="evenodd" d="{outline}"/>'
            x += advance
        return outlines + rect(12, 119, 216, 3, accent) + t(257, 127, 'NEXT STAGE', 24, 650, 3)
    return (mark(c, 430, 11, .79, ink, accent) + t(15, 51, 'Data 10K', 29, 500)
            + rect(16, 66, 394, 2, accent) + t(15, 123, 'NEXT STAGE', 62, 760, -2))


def pattern(c, w, h, color, accent):
    key = c['id']
    if key == 'limiar':
        return ''.join(f'<path d="M{100+i*88} {h}V{160+i*40}L{w-160+i*40} {i*59-20}V{h}" fill="none" stroke="{color}" stroke-width="3"/>' for i in range(5))
    if key == 'trama':
        return ''.join(f'<path d="M{-190+i*120} {h+50}L{w*.6+i*85} -40Q{w+100} {h*.36} {w*.59+i*64} {h+80}" fill="none" stroke="{color}" stroke-width="4"/>' for i in range(5))
    if key == 'estratos':
        return ''.join(f'<path d="M0 {h-40-i*66}L{w*.63} {h-155-i*72}L{w} {h-108-i*67}" fill="none" stroke="{accent if i==1 else color}" stroke-width="{10 if i==1 else 3}"/>' for i in range(7))
    if key == 'matriz':
        return group(w*.12, -h*.82, h/45, c['marca'].replace('"P"', f'"{color}"'))
    return (''.join(rect(0, i*51, w, 2, color) for i in range(1, int(h/51)+1))
            + rect(w*.69, 0, 2, h, accent)
            + f'<path d="M{w*.71} {h*.46}h80l31 -39h110" fill="none" stroke="{accent}" stroke-width="3"/>')


def artwork(c):
    ink, paper, accent, mid = (c[key] for key in ('tinta', 'papel', 'acento', 'meio'))
    light_accent = mid
    yield 'logo-claro', 535, 145, signature(c, ink, light_accent)
    yield 'logo-escuro', 535, 145, signature(c, paper, accent)
    for key, primary, secondary in [('claro', ink, mid), ('escuro', paper, accent), ('preto', '#000000', '#000000'), ('branco', '#FFFFFF', '#FFFFFF')]:
        yield f'simbolo-{key}', 108, 108, mark(c, 4, 4, 1, primary, secondary)
    yield 'logo-preto', 535, 145, signature(c, '#000000', '#000000')
    yield 'logo-branco', 535, 145, signature(c, '#FFFFFF', '#FFFFFF')
    yield 'avatar', 400, 400, rect(0, 0, 400, 400, ink) + mark(c, 94, 94, 2.12, paper, accent)
    yield 'grafismo', 800, 500, rect(0, 0, 800, 500, ink) + pattern(c, 800, 500, mid, accent)

    # Capa de Página. Mantém a mensagem longe da região inferior esquerda do avatar.
    w, h = 1512, 256
    banner = {
        'limiar': (328, 'Seu próximo passo em dados.'),
        'trama': (395, 'Prática que orienta decisões.'),
        'estratos': (328, 'Competência em camadas.'),
        'matriz': (328, 'Mostre como você pensa.'),
        'margem': (350, 'Avance com critério.'),
    }
    x, headline = banner[c['id']]
    yield 'linkedin', w, h, (
        rect(0, 0, w, h, ink) + group(912, -41, .8, pattern(c, 800, 500, mid, accent))
        + rect(x-28, 54, 4, 145, accent) + label(c, x, 95, 'EDUCAÇÃO E MENTORIA EM DADOS', 22, accent, 650, 3)
        + label(c, x-4, 166, headline, 55, paper, 750, -2)
        + mark(c, 1318, 83, .93, paper, accent))
    w, h = 1500, 500
    yield 'tally', w, h, (
        rect(0, 0, w, h, ink) + pattern(c, w, h, mid, accent)
        + rect(555, 156, 390, 188, ink) + group(580, 204, .64, signature(c, paper, accent)))

    w, h = 1080, 1350
    top = rect(0, 0, w, h, paper) + group(64, 59, .52, signature(c, ink, mid))
    top += rect(64, 193, 952, 2, ink) + label(c, 64, 255, 'PORTFÓLIO EM DADOS', 29, mid, 750, 4)
    layouts = {
        'limiar': ('A pergunta', 'vem antes', 'do gráfico.'),
        'trama': ('Conecte a', 'métrica à', 'decisão.'),
        'estratos': ('Construa', 'um caso em', 'três camadas.'),
        'matriz': ('Documente', 'por que você', 'fez assim.'),
        'margem': ('Que decisão', 'sua análise', 'mudaria?'),
    }
    for i, line in enumerate(layouts[c['id']]):
        top += label(c, 61, 386+i*114, line, 112, ink, 760, -5)
    top += rect(0, 702, w, 648, ink)
    top += ('<defs><clipPath id="grafismo-post"><rect x="660" y="702" width="420" height="648"/></clipPath></defs>'
            f'<g clip-path="url(#grafismo-post)">{group(660, 702, 1, pattern(c, 420, 648, mid, mid))}</g>')
    for i, (title, detail) in enumerate((
        ('Contexto', 'Nomeie a decisão que precisa ser tomada.'),
        ('Evidência', 'Mostre a métrica e um limite dos dados.'),
        ('Ação', 'Proponha um próximo passo verificável.'),
    )):
        y = 825 + i*159
        top += label(c, 65, y, f'0{i+1}', 34, accent, 720)
        top += label(c, 149, y, title, 53, paper, 750, -1)
        top += label(c, 149, y+52, detail, 31, paper, 460)
    yield 'post', w, h, top


def export(c, env):
    folder = SRC / c['id']
    dest = OUT / c['id']
    folder.mkdir(exist_ok=True)
    dest.mkdir(parents=True, exist_ok=True)
    for key, w, h, body in artwork(c):
        editavel = folder / f'{key}.svg'
        vetor = dest / editavel.name
        editavel.write_text(svg(w, h, f'{NOME} · {c["nome"]} · {key}', body), encoding='utf-8')
        subprocess.run(['inkscape', str(editavel), '--export-text-to-path', '--export-plain-svg',
                        f'--export-filename={vetor}'], check=True, env=env)
        subprocess.run(['inkscape', str(vetor), f'--export-filename={vetor.with_suffix(".png")}'],
                       check=True, env=env)
    tokens = {k: c[k] for k in ('tinta', 'papel', 'acento', 'meio', 'fonte')}
    (folder / 'tokens.json').write_text(json.dumps(tokens, indent=2, ensure_ascii=False) + '\n')
    (folder / 'landing.html').write_text(landing(c), encoding='utf-8')


def img(c, key, alt='', suffix='svg', attrs=''):
    return f'<img src="exports/rodada-2/{c["id"]}/{key}.{suffix}" alt="{escape(alt)}" {attrs}>'


def section():
    nav = ''.join(f'<a href="#r2-{c["id"]}">{c["nome"]}</a>' for c in CONCEITOS)
    rows = ''
    cards = ''
    for c in CONCEITOS:
        key = c['id']
        score = sum(Decimal(str(nota)) * peso for nota, peso in zip(c['nota'], PESOS)) / 100
        total = str(score.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)).replace('.', ',')
        cells = ''.join(f'<td>{v:.1f}</td>'.replace('.', ',') for v in c['nota'])
        rows += f'<tr><th scope="row"><a href="#r2-{key}">{c["nome"]}</a></th>{cells}<td><strong>{total}</strong></td></tr>'
        swatches = ''.join(f'<li><i style="background:{c[k]}"></i><span>{k.capitalize()}<small>{c[k]}</small></span></li>'
                           for k in ('tinta', 'papel', 'acento', 'meio'))
        proofs = ''.join(f'<div class="r2-proof r2-{tone}">{img(c, "logo-"+tone, NOME)}'
                         f'<span>{title}</span></div>' for tone, title in (
                             ('claro', 'Fundo claro'), ('escuro', 'Fundo escuro'), ('preto', 'Monocromático'), ('branco', 'Monocromático reverso')))
        reduction = ''.join(f'<span>{img(c, "simbolo-claro", "", attrs=f"width={n} height={n}")} {n} px</span>' for n in (24, 32, 48))
        apps = ''.join(f'<figure class="r2-{asset}">{img(c, asset, title, "png", "loading=lazy")}'
                       f'<figcaption><a href="exports/rodada-2/{key}/{asset}.png">{title} · PNG</a></figcaption></figure>'
                       for asset, title in (('linkedin', 'Capa LinkedIn'), ('tally', 'Cabeçalho Tally'), ('avatar', 'Avatar'), ('post', 'Post educacional')))
        previews = f'previews/rodada-2/{key}'
        source = f'source/rodada-2/{key}'
        assets = ''.join(
            f'<li>{asset} · <a href="{source}/{asset}.svg">Editável</a> · '
            f'<a href="exports/rodada-2/{key}/{asset}.svg">SVG em curvas</a> · '
            f'<a href="exports/rodada-2/{key}/{asset}.png">PNG</a></li>'
            for asset in ('logo-claro', 'logo-escuro', 'logo-preto', 'logo-branco', 'simbolo-claro',
                          'simbolo-escuro', 'simbolo-preto', 'simbolo-branco', 'avatar', 'linkedin', 'tally', 'post', 'grafismo'))
        cards += f'''<article class="r2-card" id="r2-{key}" style="--r2-ink:{c['tinta']};--r2-paper:{c['papel']};--r2-signal:{c['acento']}">
<h3>{c['nome']}</h3><div class="r2-lockup">{img(c, 'logo-escuro', NOME)}{img(c, 'simbolo-escuro', 'Símbolo isolado')}</div>
<div class="r2-story"><p>{c['ideia']}</p><p>{c['risco']}</p></div>
<div class="r2-story"><div><h4>Sistema visual</h4><ul class="swatches">{swatches}</ul>
<p><strong>{c['fonte']}</strong> em títulos e textos. {c['regra']}</p>
<p><a href="{source}/tokens.json">Tokens de identidade</a></p></div>
{img(c, 'grafismo', 'Amostra do grafismo', attrs='loading=lazy')}</div>
<h4>Assinaturas e redução</h4><div class="r2-proofs">{proofs}</div>
<div class="reduction">{reduction}</div>
<h4>Aplicações</h4><div class="r2-apps">{apps}
<figure class="r2-landing"><a href="{source}/landing.html"><img src="{previews}-desktop.png" alt="Abrir simulação responsiva da landing page" loading="lazy"></a>
<figcaption><a href="{source}/landing.html">Landing page editável · HTML</a> · <a href="{previews}-mobile.png">Preview mobile</a></figcaption></figure></div>
<details><summary>Arquivos editáveis e exportações</summary><ul class="r2-assets">{assets}</ul></details>
</article>'''
    return f'''<section id="rodada-2" aria-labelledby="titulo-rodada-2">
<div class="r2-intro"><p class="eyebrow">Estudos de marca / v2</p>
<h2 id="titulo-rodada-2">Cinco caminhos para a próxima etapa.</h2>
<p>A primeira avaliação elegeu Limiar para exploração, com 7,6/10. Encaixe recebeu 7,1/10 e Caderno, 5,6/10. A escolha do logotipo segue em aberto.</p>
<nav aria-label="Conceitos da segunda rodada">{nav}</nav>
<p><a href="RODADA-2.md">Direção criativa, referências, licenças e revisão</a></p></div>
{cards}
<div class="r2-comparison"><h3>Avaliação da segunda rodada</h3>
<p>Autoavaliação editorial em escala de 0 a 10. A nota ponderada agrega os seis critérios.</p>
<div class="r2-table" tabindex="0" role="region" aria-label="Comparação das cinco propostas">
<table><caption>Notas por critério</caption><thead><tr><th scope="col">Proposta</th><th scope="col">Originalidade 25%</th>
<th scope="col">Premium 20%</th><th scope="col">Reconhecimento 20%</th><th scope="col">Posicionamento 15%</th>
<th scope="col">Versatilidade 10%</th><th scope="col">Legibilidade 10%</th><th scope="col">Total</th></tr></thead><tbody>{rows}</tbody></table></div>
<p><strong>Recomendação para aprovação</strong></p><p>Limiar refinado é a recomendação para a escolha de direção. Matriz 10K é a alternativa quando o nome precisar carregar sozinho a distinção visual. A identidade definitiva aguarda sua aprovação.</p></div>
</section>'''


def landing(c):
    template = (SRC / 'landing.template.html').read_text()
    return template.format(**c, titulo_1=c['titulo'][0], titulo_2=c['titulo'][1])


if __name__ == '__main__':
    with TemporaryDirectory(prefix='data10k-fonts-') as temporary:
        config = Path(temporary) / 'fonts.conf'
        config.write_text(f'<fontconfig><include>/etc/fonts/fonts.conf</include><dir>{SRC / "fonts"}</dir><cachedir>{temporary}/cache</cachedir></fontconfig>')
        env = dict(os.environ, FONTCONFIG_FILE=str(config), INKSCAPE_PROFILE_DIR=temporary)
        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(lambda concept: export(concept, env), CONCEITOS))
    (SRC / 'secao.html').write_text(section(), encoding='utf-8')
