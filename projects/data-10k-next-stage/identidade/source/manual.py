"""Monta o catálogo HTML com links para as versões de cada peça."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def links(key):
    return (f'<a href="source/{key}.svg" download>SVG editável</a> '
            f'<a href="svg/{key}.svg" download>SVG em curvas</a> '
            f'<a href="png/{key}.png" download>PNG</a>')


def asset(key, label, classes='', extra='', alt=None):
    return (f'<figure class="asset {classes}"><img src="png/{key}.png" alt="{escape(alt or label)}" loading="lazy">'
            f'<figcaption><strong>{label}</strong>{links(key)} {extra}</figcaption></figure>')


def proof(key, label, classes=''):
    return (f'<figure class="asset"><div class="lockup {classes}"><img src="svg/{key}.svg" alt="{label}"></div>'
            f'<figcaption><strong>{label}</strong>{links(key)}</figcaption></figure>')


def build():
    tones = ('claro', 'escuro', 'preto', 'branco')
    tone_names = ('fundo claro', 'fundo escuro', 'preto', 'branco')
    classes = ('', 'dark', 'monocromatico-preto', 'monocromatico-branco')
    marks = ''.join(proof(f'{layout}-{tone}', f'{name} · {label}', f'{css} {layout_css}')
                    for layout, name, layout_css in (
                        ('horizontal', 'Horizontal', ''),
                        ('vertical', 'Vertical', 'vertical'),
                        ('simbolo', 'Símbolo', 'symbol'))
                    for tone, label, css in zip(tones, tone_names, classes))
    social = ''.join([
        asset('linkedin-perfil', 'Banner para perfil pessoal · 1584 × 396 px', 'application-wide', alt='Seu próximo passo em dados. Educação e mentoria em dados.'),
        asset('linkedin-empresa', 'Banner para página empresarial · 1512 × 256 px', 'application-wide', alt='Educação e mentoria em dados, com o zero cortado à esquerda.'),
        asset('avatar', 'Avatar LinkedIn · 400 × 400 px', 'square round'),
        asset('post-educacional', 'Template educacional · 1080 × 1350 px', alt='A pergunta vem antes do gráfico. Estruture o portfólio em pergunta, evidência e ação.'),
        asset('post-mentoria', 'Template de divulgação da mentoria · 1080 × 1350 px', alt='Planeje sua evolução em dados. A mentoria orienta escolhas de estudo e carreira. Conheça a lista de espera.'),
        asset('post-lista', 'Template da lista de espera · 1080 × 1350 px', alt='Seu próximo passo em dados. Entre na lista de espera para receber novidades e a abertura das inscrições.'),
    ])
    slide_alts = (
        'Um caso que mostra como você pensa. Da pergunta à decisão em três etapas.',
        'Comece pela decisão. Qual etapa do cadastro deve ser investigada primeiro?',
        'Dê contexto à métrica. Compare a taxa por etapa e o número de sessões.',
        'Proponha um teste. Simplifique um campo e meça a taxa de conclusão.',
        'Feche o raciocínio. Registre a hipótese, como medi-la e o que investigar.',
    )
    slides = ''.join(asset(f'carrossel-{i:02d}', f'Página {i}', alt=alt) for i, alt in enumerate(slide_alts, 1))
    template = (ROOT/'source/manual.template.html').read_text(encoding='utf-8')
    blocks = {
        'marks': marks, 'social': social, 'slides': slides,
        'marks-extra': asset('favicon', 'Favicon · 48 px', 'square',
                             '<a href="png/favicon-16.png" download>PNG 16 px</a> <a href="png/favicon-32.png" download>PNG 32 px</a>'),
        'graphics': asset('grafismo-grade', 'Grade para organizar conteúdo') + asset('grafismo-plano', 'Plano diagonal para separar superfícies'),
        'tally': asset('tally-capa', 'Cabeçalho · 1500 × 420 px', 'application-wide') + asset('tally-logo', 'Logotipo Tally · 200 × 200 px', 'square'),
    }
    for key, value in blocks.items():
        template = template.replace(f'<!-- {key} -->', value)
    (ROOT/'manual.html').write_text(template, encoding='utf-8')


if __name__ == '__main__':
    build()
