# Matriz 10K · Validação e aprovação final

**Status atual: identidade visual aprovada em D06.** O relatório registra o trabalho de consolidação e as verificações realizadas antes da aprovação. [Decisões aprovadas](../DECISIONS.md) · [Checklist de lançamento](../LANCAMENTO.md)

## Direção e repasses da consolidação

A decisão D05 adota Matriz 10K, o nome Data 10K Next Stage, o zero cortado, a construção angular, a paleta e Sora. As assinaturas refinadas e aplicações formam o conjunto definitivo submetido à aprovação final. A meta é demonstrar educação e evolução profissional com um caso de prática, contraste claro e acentos pontuais. O zero aparece como assinatura, com a grade e o plano diagonal servindo a organização do conteúdo. Essa distribuição reduz a presença de códigos visuais de jogos, e-sports e cripto. [Decisões do projeto](../DECISIONS.md)

| Etapa | Entradas | Entregáveis e destinatário | Decisões vigentes | Critério e pendência |
| --- | --- | --- | --- | --- |
| Direção criativa e redação | D05, públicos do briefing, captação inicial | Proposta de valor, slogan e descritor aplicados para identidade e web | D01–D05 | Aprendizado e carreira explícitos. Slogan, descritor e textos aguardam aprovação. |
| Logo design | Matrizes vetoriais aprovadas da segunda rodada | Assinaturas horizontal, vertical, símbolo, favicon e avatar para identidade e peças | D05 | Curvas principais preservadas. Conferir redução e aprovar acabamento. |
| Identidade visual | Paleta aprovada, Sora e avaliação de Inter | Manual HTML, tokens e grafismos para produção | D05 | Pares de contraste e hierarquia por função. Inter complementar aguarda aprovação. |
| Design gráfico | Regras de escala, conteúdo educacional e canais | Duas capas LinkedIn, avatar, três posts, carrossel e ativos Tally para revisão | D01 e D05 | Mensagem legível no recorte simulado. Confirmar visualização no destino antes de veicular. |
| UI/UX | Proposta de valor, CTA, identidade e fluxo de cadastro | Landing responsiva e simulação Tally para revisão | D01 e D05 | CTA, validação e confirmação operáveis por teclado. URL real, privacidade, política de contato e responsáveis aguardam definição. |
| Design review | Kit consolidado e estados renderizados | Este relatório e provas para aprovação final | D03 e D05 | Correções reinspecionadas. Aprovação final e publicação são etapas posteriores. |

## Inventário e edição

- [Manual e catálogo de arquivos](manual.html) com download por peça. `source/` mantém o desenho em curvas e as camadas tipográficas vivas onde aplicável. `svg/` contém os exportáveis em curvas e `png/` os PNGs. Os PNGs das assinaturas e do símbolo têm fundo transparente. Avatar, logotipo Tally e favicon têm fundo tinta para estabilidade em superfícies diferentes.
- [Tokens CSS](tokens.css) e [tokens JSON](tokens.json). A paleta segue as quatro cores da proposta Matriz 10K. Sora é a principal. Inter é a proposta complementar pelo corpo mais estável em campos e texto contínuo. As fontes variáveis locais e suas licenças OFL acompanham o kit. [Sora](https://github.com/google/fonts/tree/main/ofl/sora) · [Inter](https://github.com/google/fonts/tree/main/ofl/inter)
- [Carrossel](carrossel-linkedin.pdf) em PDF de cinco páginas. As pranchas individuais estão no manual. As capas usam as especificações de perfil pessoal e página empresarial. O avatar usa o formato de página. [Perfil do LinkedIn](https://www.linkedin.com/help/linkedin/answer/a568217) · [Páginas do LinkedIn](https://www.linkedin.com/help/linkedin/answer/a563309)
- [Landing page](landing.html) e [fluxo Tally](tally.html). O CTA usa o destino local. Para ativar captação, configure o formulário no Tally, revise a operação e a política de privacidade e substitua os dois links `href="tally.html"` da landing pela URL aprovada. A capa tem 1500 × 420 px e o logo 200 × 200 px. [Configuração do Tally](https://tally.so/help/customize-your-form)
- A execução local de `python -B identidade/source/build.py` na pasta do projeto recompõe os vetores, PNGs, PDF e CSS de tokens com Inkscape e pdfunite. `python -B identidade/source/manual.py` recompõe o catálogo HTML. Para editar os SVGs de texto vivo, instale as fontes locais ou use um editor com acesso a elas.

## Contraste

| Par em uso | Razão |
| --- | ---: |
| Tinta e papel | 13,91:1 |
| Tinta e rosa | 9,16:1 |
| Ameixa e papel | 6,29:1 |

Os pares de texto e fundo acima atendem ao mínimo de 4,5:1 para texto comum. Os traços de grade e planos gráficos têm função decorativa. [WCAG 2.2](https://www.w3.org/TR/WCAG22/#contrast-minimum)

## Revisão das provas visuais

| Gravidade e local | Evidência e correção | Resultado observado |
| --- | --- | --- |
| Importante · Capas LinkedIn | O primeiro passe reduzia Next Stage a uma linha pequena na miniatura. A composição agora usa símbolo isolado e mensagem em duas linhas, afastados da área do avatar. | As duas capas mantêm mensagem completa e símbolo visível no recorte central simulado de 60% da largura e 76% da altura. |
| Ajuste · Capa Tally | O plano rosa atravessava a assinatura. Desloquei a transição de cor à direita da marca. | O bloco nominal permanece sobre papel no recorte central de 850 × 420 px. |
| Ajuste · Carrossel | A primeira composição repetia a estrutura sem demonstrar o caso ao longo das páginas. Acrescentei evidência contextual e progressão ao rodapé. | O PDF tem cinco páginas e as provas mostram a mesma sequência de pergunta, evidência e ação. |
| Ajuste · Marca | Reequilibrei os intervalos em DATA 10K e aumentei Next Stage na horizontal, alinhando sua borda à direita do nome principal. | Os sete contornos do letreiramento e o contorno do símbolo coincidem com os aprovados. Os limites foram testados a 240, 144, 24 e 16 px. |
| Ajuste · Landing mobile | A assinatura horizontal do cabeçalho teria largura abaixo da mínima. O cabeçalho estreito usa o símbolo de 48 px com o mesmo rótulo de navegação. | A marca conserva a leitura no cabeçalho estreito. |

[Assinaturas](previews/assinaturas.png) · [Redução em tamanho real](previews/reducao.png) · [Recortes](previews/recortes.png) · [Posts](previews/posts.png) · [Carrossel](previews/carrossel.png)

As provas de capa representam sobreposição aproximada do avatar à esquerda e recorte central. A plataforma pode escolher recorte e posição diferentes. Validação na página real e percepção junto ao público ficam para a etapa de veiculação.

## Verificação técnica

- Conferência de 28 arquivos SVG de produção, 28 SVGs autocontidos em curvas e 30 PNGs, incluindo os tamanhos adicionais do favicon. Verifiquei dimensões, canal alfa nas variantes transparentes, ausência de fontes externas nos SVGs em curvas e limites de arquivo das capas LinkedIn. A paleta e os sete desenhos de letra são iguais aos do conceito aprovado.
- Inspeção de legibilidade e consistência nas pranchas de assinaturas, escala, capas, posts e carrossel. O PDF foi verificado com cinco páginas.
- Validação do estúdio com `npm test` concluída.
- Chromium a 1440, 390 e 320 CSS px. Conferi ausência de rolagem horizontal na apresentação, no manual, na landing e no Tally local. Validei carregamento dos ativos, foco visível, acesso por teclado e os dois destinos do CTA.
- Testei formulário vazio, e-mail inválido, contato obrigatório, inscrição com ou sem momento de carreira, confirmação, foco na mensagem e reinício. A simulação limpa os campos e mantém armazenamento local e de sessão vazios. [Estado de erro](previews/tally-erro-mobile.png) · [Confirmação](previews/tally-confirmacao-mobile.png)
- O carrossel em PDF tem texto selecionável e fontes embutidas. A exportação PDF carece de marcação estrutural. O manual oferece alternativa em HTML com descrições dos slides e dos posts para apoiar a preparação da publicação.

## Pontos avaliados na aprovação visual

- Acabamento das assinaturas e tamanhos mínimos.
- Inter como complemento de Sora.
- Slogan “Seu próximo passo em dados”, descritor “Educação e mentoria em dados” e redação das peças de captação.
- Manual, templates, landing e fluxo da lista de espera.
A configuração dos canais, a pesquisa de mercado e a comunicação comercial seguem no [checklist de lançamento](../LANCAMENTO.md).
