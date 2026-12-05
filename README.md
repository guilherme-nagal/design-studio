# Design Studio AI

Estúdio modular de design, branding, marketing e experiência do usuário para trabalhar com projetos independentes no Codex.

## Uso

Abra o repositório no Codex e descreva a entrega para seleção automática, ou invoque a skill com `$nome-da-skill`. Informe a entrega, o contexto e os caminhos dos materiais disponíveis. As skills operam individualmente com os insumos da conversa ou do projeto. Para coordenar várias entregas, comece pela direção criativa e aplique cada especialidade conforme a sequência definida. [Documentação oficial de skills](https://learn.chatgpt.com/docs/build-skills)

| Skill | Responsabilidade e entrega | Exemplo de pedido individual |
| --- | --- | --- |
| `$creative-direction` | Direção, critérios e sequência de entregas | Defina a direção criativa e os pontos de aprovação a partir do briefing. |
| `$brand-strategy` | Posicionamento, público, personalidade e provas | Proponha o posicionamento e indique quais diferenciais ainda exigem evidência. |
| `$logo-design` | Logotipo, variações e testes de reprodução | Crie o SVG a partir do briefing e mostre as variantes em tamanho reduzido. |
| `$visual-identity` | Sistema visual, tokens e regras de aplicação | Monte uma prancha tipográfica e defina papéis de cor para a interface. |
| `$ui-ux-design` | Fluxo, interação e protótipo | Especifique as rotas condicionais do formulário Tally e entregue um preview navegável. |
| `$graphic-design` | Composição e exportação de peças gráficas | Adapte esta peça ao formato vertical com os insumos aprovados. |
| `$copywriting` | Redação e variantes de mensagem | Escreva um título e CTAs para o público e a oferta descritos. |
| `$conversion-design` | Hipóteses de conversão e mensuração | Priorize hipóteses para reduzir abandono e defina os eventos de medição. |
| `$design-review` | Auditoria de artefatos e refinamentos verificáveis | Revise a prancha em escala reduzida e registre achados com evidência. |

A direção criativa coordena escolhas e entregas, enquanto a estratégia de marca define o posicionamento. O logotipo é um insumo do sistema visual, que por sua vez orienta as peças e interfaces. Copywriting define o texto, UI/UX define o fluxo e conversão define hipóteses e métricas. Cada especialidade verifica sua própria entrega, e a revisão dedicada avalia o material existente de ponta a ponta, conforme o escopo.

## Projetos e aprovações

Copie `templates/project/` para `projects/<projeto>/` ao iniciar um trabalho autorizado. Preencha `BRIEF.md` com requisitos e critérios de aceitação e use `DECISIONS.md` para registrar aprovações explícitas. Quando houver arquivos, use `source/` para editáveis, `exports/` para finais e `previews/` para visualização. Consulte [AGENTS.md](AGENTS.md) para as regras de coordenação e [DESIGN.md](references/DESIGN.md) para referências e integração futura de imagens.

## Fluxo de qualidade

Interprete o briefing, selecione as especialidades e produza o material. Renderize a versão produzida, inspecione o resultado no contexto de uso e registre os problemas encontrados. Quando houver correções, refine e repita a inspeção. Valide os arquivos finais e entregue os editáveis, exportações, previews e limitações. Use o formato de repasse do estúdio para passar entradas, entregáveis, decisões aprovadas, pendências e critérios de qualidade à próxima especialidade. [Fluxo e repasses no AGENTS.md](AGENTS.md)

## Ferramentas locais

O conjunto de ferramentas usa Python 3, Node.js 20 ou superior, Inkscape e ImageMagick 7. As capturas usam o pacote Playwright e o Chromium do sistema. Em um novo checkout, use `npm ci` se o Playwright ainda não estiver disponível no repositório. O script procura `chromium` e `chromium-browser` no `PATH`. Defina `CHROMIUM_PATH` para informar outro caminho para o executável já instalado.

A [prancha HTML](templates/preview/index.html) inclui um [SVG editável](templates/preview/study.svg), CSS local e uma borda transparente para testar as exportações. Na raiz, execute:

```sh
npm test
python3 tools/validate.py --svg templates/preview/study.svg
python3 tools/media.py render-svg templates/preview/study.svg tmp/preview/study.png
python3 tools/media.py render-svg templates/preview/study.svg tmp/preview/study-480.png --width 480
python3 tools/media.py inspect-image tmp/preview/study-480.png --format PNG --width 480 --height 225 --transparency transparente
node tools/preview.cjs templates/preview/index.html tmp/preview
python3 tools/media.py inspect-image tmp/preview/desktop.png --format PNG --width 1440 --transparency opaca
python3 tools/media.py inspect-image tmp/preview/mobile.png --format PNG --width 390 --transparency opaca
```

- `validate.py` verifica a estrutura das nove skills, seus links locais e os documentos obrigatórios dos projetos. Com `--svg`, verifica a raiz SVG e o `viewBox` dos arquivos informados.
- `media.py render-svg` exporta a página completa do SVG em PNG, preservando a transparência do fundo e mantendo os preenchimentos desenhados no arquivo. Use `--width` para redimensionar proporcionalmente.
- `media.py inspect-image` mostra o formato detectado, as dimensões, os canais e a presença de pixels com alfa inferior a 100%, por quadro. As expectativas são opcionais e divergências retornam código diferente de zero.
- `preview.cjs` captura arquivos HTML locais com seus assets em PNG de página inteira, com viewports de 1440 × 900 e 390 × 844 e escala de 1 pixel. Use `desktop` ou `mobile` como terceiro argumento para gerar uma única captura. Protótipos que dependem de um servidor HTTP exigem validação no ambiente em que são servidos.
- Abra os PNGs e inspecione composição, recorte, legibilidade e fundo. Para interfaces, teste reflow, teclado, foco e estados com o protótipo aberto. Registre as verificações e seus limites no briefing ou no repasse. A aprovação da entrega exige a avaliação visual correspondente.

Use `tmp/` para verificações descartáveis. Em projetos, salve fontes, exportações e previews nas pastas do próprio projeto.

## Estrutura

```text
.
├── .agents/skills/
│   ├── brand-strategy/SKILL.md
│   ├── conversion-design/SKILL.md
│   ├── copywriting/SKILL.md
│   ├── creative-direction/SKILL.md
│   ├── design-review/SKILL.md
│   ├── graphic-design/SKILL.md
│   ├── logo-design/SKILL.md
│   ├── ui-ux-design/SKILL.md
│   └── visual-identity/SKILL.md
├── .gitignore
├── AGENTS.md
├── README.md
├── projects/README.md
├── references/DESIGN.md
├── templates/
│   ├── preview/
│   │   ├── index.html
│   │   ├── preview.css
│   │   └── study.svg
│   └── project/
│       ├── BRIEF.md
│       └── DECISIONS.md
├── package.json
├── package-lock.json
└── tools/
    ├── media.py
    ├── preview.cjs
    └── validate.py
```
