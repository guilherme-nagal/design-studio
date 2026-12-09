"""Gera os SVGs, PNGs e a apresentação local a partir dos estudos."""
from concurrent.futures import ThreadPoolExecutor
from html import escape
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'source'
OUT = ROOT / 'exports'
BRAND = 'Data 10K Next Stage'
CONCEPTS = [
    dict(id='limiar', name='Limiar', hook='A forma de uma passagem.',
         idea='Um vão em negativo recorta um D angular. A moldura dá peso ao símbolo e representa a passagem para uma nova etapa profissional.',
         advantage='Tem silhueta compacta para avatar e conecta o nome Next Stage à ideia de transição.',
         tradeoff='O contraste ácido e a geometria podem sugerir um produto de software. O descritor de mentoria ajuda a situar a oferta.',
         dark='#211C47', light='#F3F0FF', accent='#D7F980', mid='#51478E',
         colors='Índigo · lavanda · lima', font='Liberation Sans', role='Sans em negrito para títulos, regular para leitura.',
         mark='<path fill="PRIMARY" fill-rule="evenodd" d="M5 8H63L95 36V64L63 92H5V8ZM28 30V70H56L72 56V44L56 30H28Z"/><path fill="ACCENT" d="M5 37H28V63H5Z"/>'),
    dict(id='caderno', name='Caderno', hook='Uma carreira em capítulos.',
         idea='Duas folhas de alturas diferentes compartilham uma lombada em negativo. O gesto de abrir um caderno aproxima a mentoria do estudo refletido.',
         advantage='A direção editorial torna aprendizado e acompanhamento perceptíveis e oferece um tom humano para conteúdo de mentoria.',
         tradeoff='A combinação de livro e serifa pode remeter a uma editora. A capa e o texto precisam manter visível o recorte de carreira em dados.',
         dark='#421F31', light='#FDF0E7', accent='#FFB18E', mid='#994E65',
         colors='Vinho · creme · pêssego', font='Liberation Serif', role='Serifa regular em títulos, Liberation Sans no texto de apoio.',
         mark='<path fill="PRIMARY" d="M5 15C22 10 36 14 46 23V91C34 81 20 78 5 83Z"/><path fill="ACCENT" d="M54 24C66 11 82 6 95 8V76C79 75 64 81 54 91Z"/>'),
    dict(id='encaixe', name='Encaixe', hook='A prática dá estrutura.',
         idea='Dois módulos se complementam ao redor de um canal em negativo. O encaixe representa competências que ganham sentido quando aplicadas juntas.',
         advantage='O módulo vira um sistema gráfico repetível, adequado a séries de conteúdo e aos diferentes campos de dados.',
         tradeoff='A leitura é mais abstrata no primeiro contato. Sem o nome, a marca pode remeter a uma ferramenta técnica.',
         dark='#102C2D', light='#E8F6EF', accent='#83E8D2', mid='#33776C',
         colors='Petróleo · névoa · turquesa', font='Liberation Mono', role='Mono em negrito nos títulos curtos, Liberation Sans no corpo.',
         mark='<path fill="PRIMARY" d="M8 8H64V27H40V44H8Z M92 92H36V73H60V56H92Z"/><path fill="ACCENT" d="M48 35H72V14H92V48H52V65H28V86H8V52H48Z"/>'),
]

def svg(w, h, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<title>{escape(title)}</title>{body}</svg>\n')

def symbol(c, x, y, scale, primary, accent):
    shape = c['mark'].replace('PRIMARY', primary).replace('ACCENT', accent)
    return f'<g transform="translate({x} {y}) scale({scale})">{shape}</g>'

def label(x, y, string, color, size, font='Liberation Sans', weight=400, anchor='start', spacing=0):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-family="{font}" font-size="{size}" '
            f'font-weight="{weight}" letter-spacing="{spacing}" text-anchor="{anchor}">{escape(string)}</text>')

def wordmark(c, x, y, scale, color, anchor='start'):
    weight = 400 if c['id'] == 'caderno' else 700
    return (f'<g transform="translate({x} {y}) scale({scale})">'
            + label(0, 0, 'Data 10K', color, 68, c['font'], weight, anchor, -2)
            + label(0, 31, 'NEXT STAGE', color, 21, weight=700, anchor=anchor, spacing=4)
            + '</g>')

def export(c, key, width, height, body, png_width=None):
    name = f'{BRAND} · {c["name"]} · {key}'
    editable = SRC / c['id'] / f'{key}.svg'
    vector = OUT / c['id'] / f'{key}.svg'
    raster = vector.with_suffix('.png')
    editable.parent.mkdir(exist_ok=True)
    vector.parent.mkdir(exist_ok=True)
    editable.write_text(svg(width, height, name, body), encoding='utf-8')
    subprocess.run(['inkscape', str(editable), '--export-text-to-path', '--export-plain-svg',
                    '--export-area-page', f'--export-filename={vector}'], check=True)
    subprocess.run(['inkscape', str(vector), f'--export-width={png_width or width}',
                    '--export-area-page', f'--export-filename={raster}'], check=True)

def artwork(c, key):
    dark, light, accent, mid = (c[k] for k in ('dark', 'light', 'accent', 'mid'))
    if key == 'perfil':
        w, h = 400, 400
        body = symbol(c, 93, 93, 2.14, light, accent)
    elif key == 'linkedin':
        w, h = 1512, 256
        body = symbol(c, 1025, -190, 6, mid, mid)
        body += wordmark(c, 770, 129, 1.16, light, 'middle')
        body += label(770, 213, 'Educação e mentoria em dados', light, 32, anchor='middle')
    else:
        w, h = 1500, 500
        if c['id'] == 'limiar':
            body = ''.join(symbol(c, x, -96, 7, mid, mid) for x in (-330, 1150))
        elif c['id'] == 'caderno':
            body = ''.join(symbol(c, x, -100, 7, mid, mid) for x in (-385, 1185))
        else:
            body = ''.join(symbol(c, x, -25, 5.5, mid, mid) for x in (-305, 1255))
        body += symbol(c, 580, 80, 3.4, light, accent)
    return w, h, f'<rect width="{w}" height="{h}" fill="{dark}"/>{body}'

def build_assets(c):
    for tone in ('principal', 'reverso', 'preto', 'branco'):
        color, accent = {
            'principal': (c['dark'], c['mid']),
            'reverso': (c['light'], c['accent']),
            'preto': ('#000000', '#000000'),
            'branco': ('#FFFFFF', '#FFFFFF'),
        }[tone]
        for layout in ('horizontal', 'vertical', 'simbolo'):
            if layout == 'horizontal':
                w, h = 455, 144
                body = symbol(c, 22, 17, 1.1, color, accent) + wordmark(c, 157, 83, .91 if c['id'] == 'encaixe' else 1, color)
            elif layout == 'vertical':
                w, h = 332, 284
                body = symbol(c, 96, 16, 1.4, color, accent) + wordmark(c, 166, 217, 1, color, 'middle')
            else:
                w, h = 116, 116
                body = symbol(c, 8, 8, 1, color, accent)
            export(c, f'{layout}-{tone}', w, h, body, 768 if layout == 'simbolo' else 1200)
    for key in ('perfil', 'linkedin', 'tally'):
        export(c, key, *artwork(c, key))

def asset(c, key, extension='svg'):
    return f'exports/{c["id"]}/{key}.{extension}'

def image(c, key, alt='', extension='svg'):
    return f'<img src="{asset(c, key, extension)}" alt="{escape(alt)}">'

def section(c):
    shades = ''.join(f'<li><i style="background:{c[key]}"></i><span>{name}<small>{c[key]}</small></span></li>'
                     for key, name in [('dark', 'Base'), ('light', 'Superfície'), ('accent', 'Acento'), ('mid', 'Grafismo')])
    variants = ''.join(
        f'<div class="proof {tone}">{image(c, layout + "-" + tone, alt)}<span>{alt}</span></div>'
        for layout, tone, alt in [('horizontal','principal','Horizontal'), ('vertical','reverso','Vertical'),
                                  ('horizontal','preto','Preto'), ('vertical','branco','Branco')])
    downloads = []
    for k, label_text in [('horizontal','Horizontal'),('vertical','Vertical'),('simbolo','Símbolo')]:
        for tone in ('principal','reverso','preto','branco'):
            links = ' '.join(f'<a href="{asset(c, k+"-"+tone, ext)}" download>{ext.upper()}</a>' for ext in ('svg','png'))
            downloads.append(f'<li>{label_text} · {tone} <span>{links}</span></li>')
    apps = []
    for key, label_text in [('perfil','Avatar de marca'),('linkedin','Capa da Página do LinkedIn'),('tally','Cabeçalho do Tally')]:
        apps.append(f'<figure class="{key}">{image(c,key,label_text,"png")}<figcaption><a href="{asset(c,key,"png")}" download>{label_text} · PNG</a></figcaption></figure>')
    return f"""
<section class="study" id="{c['id']}" style="--ink:{c['dark']};--paper:{c['light']};--signal:{c['accent']};--display:'{c['font']}'">
  <div class="study-title"><h2>{c['name']}</h2><p>{c['hook']}</p></div>
  <div class="board">
    <div class="brand-stage">{image(c,'horizontal-reverso',BRAND)}</div>
    <div class="rationale"><p>{c['idea']}</p><dl><dt>Vantagem</dt><dd>{c['advantage']}</dd><dt>Ponto de atenção</dt><dd>{c['tradeoff']}</dd></dl></div>
  </div>
  <div class="system"><div><h3>{c['colors']}</h3><ul class="swatches">{shades}</ul></div>
    <div><h3>Tipografia</h3><div class="type-sample">Dados em prática.</div><p><strong>{c['font']}</strong> · {c['role']}</p></div></div>
  <h3 class="subhead">Assinaturas e redução</h3>
  <div class="proofs">{variants}</div>
  <div class="reduction">{''.join(f'<span><img src="{asset(c,"simbolo-principal")}" width="{n}" height="{n}" alt=""> {n} px</span>' for n in (24,32,48))}</div>
  <h3 class="subhead">Aplicações</h3>
  <div class="applications">{''.join(apps)}</div>
  <details><summary>Baixar assinaturas e símbolos</summary><ul class="downloads">{''.join(downloads)}</ul></details>
</section>"""

def build_page():
    template = (SRC / 'apresentacao.html').read_text(encoding='utf-8')
    tiles = ''.join(f'<a class="tile" href="#{c["id"]}" style="--ink:{c["dark"]};--paper:{c["light"]}">'
                    f'{image(c,"simbolo-reverso")}<span>{c["name"]}</span><b aria-hidden="true">↘</b></a>' for c in CONCEPTS)
    comparisons = ''.join(f'<tr><th scope="row">{c["name"]}</th><td>{c["advantage"]}</td><td>{c["tradeoff"]}</td></tr>' for c in CONCEPTS)
    html = template.replace('<!-- tiles -->', tiles).replace('<!-- studies -->', ''.join(map(section, CONCEPTS)))
    html = html.replace('<!-- comparison -->', comparisons)
    rodada = SRC / 'rodada-2' / 'secao.html'
    if rodada.exists():
        html = html.replace('<!-- rodada-2 -->', rodada.read_text(encoding='utf-8'))
    identidade = ROOT / 'identidade' / 'source' / 'secao.html'
    if identidade.exists():
        html = html.replace('<!-- identidade-definitiva -->', identidade.read_text(encoding='utf-8'))
    (ROOT / 'index.html').write_text(html, encoding='utf-8')

if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(build_assets, CONCEPTS))
    build_page()
