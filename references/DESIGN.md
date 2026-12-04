# Referências de design

- Use o guia de skills para confirmar descoberta, invocação e estrutura. [OpenAI — Build skills](https://learn.chatgpt.com/docs/build-skills)
- Ao revisar uma interface, verifique contraste mínimo de 4,5:1 para texto comum, 3:1 para texto grande e 3:1 para informações visuais exigidas pelo critério de contraste não textual. Navegue por teclado, confira se o foco permanece visível e teste reflow a 320 CSS px quando aplicável. Registre exceções e critérios examinados. [W3C — WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- Para tokens que precisam circular entre ferramentas, use o formato DTCG com tipos e referências explícitas. Para protótipos simples, propriedades customizadas do CSS podem representar os papéis semânticos diretamente. [DTCG — Design Tokens Format Module](https://www.designtokens.org/TR/2025.10/)
- Em formulários condicionais, reproduza cada rota e verifique a obrigatoriedade dos campos, inclusive após mudar uma resposta anterior. Para Tally, confirme a posição das regras e a configuração inicial dos blocos exibidos sob condição. [Tally — Lógica condicional](https://tally.so/help/conditional-form-logic)

## Integração futura de imagens

Um gerador local ou serviço autorizado pode fornecer imagens da mesma forma que uma fonte externa de insumos. Registre junto ao arquivo sua origem, ferramenta, data, licença ou termos aplicáveis, permissões de uso e transformações. Revise o material em escala final, incluindo artefatos visuais, semelhanças indesejadas e legibilidade. Mantenha credenciais fora do repositório. Considere a confidencialidade do briefing antes de enviar dados a qualquer serviço.
