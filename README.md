# Design Studio AI

Estúdio modular de design, branding, marketing e experiência do usuário para trabalhar com projetos independentes no Codex.

## Uso

Abra o repositório no Codex e invoque a skill com `$nome-da-skill`. Informe a entrega, o contexto e os caminhos dos materiais disponíveis. As skills operam individualmente com os insumos da conversa ou do projeto. Para coordenar várias entregas, comece pela direção criativa e aplique cada especialidade conforme a sequência definida. [Documentação oficial de skills](https://learn.chatgpt.com/docs/build-skills)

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

## Prancha e validação

Abra [a prancha HTML](templates/preview/index.html) em um navegador. Ela apresenta um [SVG editável](templates/preview/study.svg) em duas escalas. O estudo geométrico serve para verificar o fluxo visual da infraestrutura.

Execute `python3 tools/validate.py` na raiz. O validador confere os nove pontos de entrada, o formato de frontmatter adotado, referências locais nas skills, os documentos obrigatórios dos projetos e o `viewBox` da amostra SVG. A matriz acima serve para verificar o escopo e a invocação individual das skills.

## Dependências

Python 3 com biblioteca padrão para a validação e um navegador para visualizar a prancha. O validador de referência `quick_validate.py` da skill creator usa PyYAML. Ferramentas de exportação raster ou PDF e integrações com Tally ou geradores de imagens só são necessárias quando o trabalho exigir esses recursos.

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
└── tools/validate.py
```
