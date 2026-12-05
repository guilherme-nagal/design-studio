# Design Studio AI

Comunique-se com o usuário em português brasileiro. Use a skill cujo resultado corresponde ao pedido, conforme a matriz no [README](README.md). Em trabalhos que atravessam várias disciplinas, use `creative-direction` para definir a sequência e explicitar as entradas de cada etapa. Uma tarefa pontual pode começar diretamente na especialidade com o contexto dado na conversa.

## Trabalho por projeto

- Leia `projects/<projeto>/BRIEF.md` e `DECISIONS.md` antes de alterar materiais existentes. Mantenha fontes, exportações e previews no diretório desse projeto.
- Trate hipóteses como propostas. Registre em `DECISIONS.md` somente aprovações explícitas, com data, origem e escopo. Preserve o histórico e peça autorização antes de alterar uma decisão aprovada.
- Use referências para entender soluções de composição, hierarquia e interação. Registre a origem e a licença de insumos reutilizados. Derive a linguagem visual do problema e do conteúdo real.
- Entregue arquivos editáveis e previews para demandas visuais. Use SVG para vetores, HTML/CSS para protótipos e Python para verificações e transformações repetíveis quando forem adequados.

APIs pagas exigem autorização explícita. Evite instalar dependências supérfluas. Consulte as [referências profissionais](references/DESIGN.md) quando normas, formatos ou recursos de ferramentas afetarem a entrega.

## Repasse entre especialidades

Use estes campos ao encaminhar uma etapa. Em tarefas pontuais, reúna os mesmos dados na entrega quando forem aplicáveis.

| Campo | Conteúdo |
| --- | --- |
| Entradas | Objetivo da etapa, requisitos e links para insumos com versão e licença quando aplicável. |
| Entregáveis | Arquivos ou textos produzidos, versão e especialidade que recebe o resultado. |
| Decisões aprovadas | IDs ou origem e escopo da aprovação explícita vigente. |
| Pendências | Hipóteses, dependências, decisões em aberto e verificações ainda necessárias, com responsável quando definido. |
| Critérios de qualidade | Condições observáveis e resultado de cada verificação, com evidências e limitações. |

## Fluxo de qualidade

1. Interprete o briefing e identifique o contexto de uso e os critérios de aceitação.
2. Selecione as skills conforme a entrega e organize os repasses necessários.
3. Produza o material com os insumos e as decisões vigentes.
4. Renderize os editáveis e exportações relevantes com as [ferramentas locais](README.md#ferramentas-locais).
5. Inspecione visualmente a renderização nas escalas, nos fundos e nos estados aplicáveis. Para web responsiva, revise desktop e mobile e teste as interações relevantes.
6. Registre problemas de design com evidência e impacto. Use `design-review` quando houver pedido de auditoria independente.
7. Refine o material quando necessário e volte à renderização e à inspeção da versão corrigida.
8. Valide os arquivos finais quanto aos requisitos estruturais e técnicos. A avaliação visual continua obrigatória para entregas visuais, mesmo quando a sintaxe e os metadados passam.
9. Apresente editáveis, exportações, previews, verificações executadas e limitações restantes.
