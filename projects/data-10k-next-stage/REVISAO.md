# Revisão de design · Data 10K Next Stage

## Entradas e condições

Estudos de marca da rodada v1, [briefing](BRIEF.md), [decisões D01–D03](DECISIONS.md), vetores e exportações dos três conceitos. O objetivo da revisão foi comparar clareza em miniatura, consistência entre as peças e pontos de falha de reprodução. A aprovação de direção continua com o solicitante.

## Achados e refinamentos

| Gravidade | Local e evidência | Impacto | Correção e reteste |
| --- | --- | --- | --- |
| Importante | Encaixe, assinatura horizontal. O K ficava parcialmente fora da prancheta no render inicial. | Prejudicava a leitura do nome. | Redução de 9% na escala do lettering horizontal. As quatro variantes horizontais conservam margem direita. |
| Importante | Capas LinkedIn, três conceitos. O descritor de 22 px virava cerca de 5 px na miniatura exibida em celular. | O leitor podia ver a marca sem entender a oferta. | Aumento para 32 px no arquivo de 1512 px e deslocamento do grafismo lateral para liberar o bloco de texto. No preview de 358 px o descritor fica com aproximadamente 8 px. O texto institucional deve repetir a categoria no canal. |
| Ajuste | Limiar, leitura monocromática. O acento cromático desaparece, mas o recorte interior mantém a leitura de D. | A ideia de passagem é menos explícita sem contexto verbal. | Nas peças de captação foi usada a versão reversa bicolor. A assinatura preta e a branca preservam o contorno. |
| Ajuste | Caderno, vista isolada. As folhas curvas remetem a livro e a tipografia serifada reforça o repertório editorial. | Possível leitura como editora. | O descritor explícito permanece no LinkedIn e o título proposto para o formulário nomeia mentoria e dados. A leitura pelo público ainda precisa de teste. |
| Ajuste | Encaixe, símbolo isolado a 24 px. Os canais internos são mais finos que os vazios das outras propostas. | Compressão e escalas menores podem fundir as juntas. | Adotar 32 px como mínimo de uso proposto para Encaixe. A 32 e 48 px, a separação é visível no preview. |

## Regras de reprodução propostas

- Símbolos Limiar e Caderno a partir de 24 px em ambiente digital. Encaixe a partir de 32 px. Para leitura de “NEXT STAGE”, partir de 220 px de largura em assinaturas horizontais e de 160 px nas verticais. Nos espaços menores, usar símbolo e nome no texto do canal.
- A versão principal vai sobre a superfície clara da proposta. A reversa vai sobre a base escura. Preto em fundos claros e branco em fundos escuros.
- Usar a base e a superfície como par de texto. Acentos claros funcionam sobre a base escura. Reservar a cor intermediária para grafismos e acentos do símbolo. Na interface, texto comum mira contraste de pelo menos 4,5:1. [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- A largura de 1500 px da capa do Tally foi atendida no estudo. O título e o CTA ficam fora da arte, em texto editável, e o símbolo permanece no centro para tolerar cortes laterais. [Tally](https://tally.so/help/faq)

## Evidências e limites

[Desktop](previews/desktop.png), [mobile](previews/mobile.png), [aplicações](previews/aplicacoes.png) e [assinaturas](previews/assinaturas.png). As provas de redução estão na apresentação em 24, 32 e 48 px. A comparação usa os mesmos formatos para que diferenças de leitura venham do símbolo, composição e tipografia.

Os recortes do LinkedIn e do Tally foram simulados localmente. A visualização no canal real, a compreensão com participantes e a pesquisa de disponibilidade de marca ficam pendentes. A análise de acessibilidade se restringe à apresentação de estudos.

A validação estrutural do estúdio passou. Inkscape exportou 36 assinaturas e símbolos com fundo transparente e nove peças com fundo opaco, todos em SVG com curvas e PNG. O ImageMagick confirmou as dimensões, a transparência e a margem direita das assinaturas. Os pares superfície/base atingiram 14,16:1 (Limiar), 12,77:1 (Caderno) e 13,28:1 (Encaixe). Os acentos sobre a base atingiram 13,43:1, 8,11:1 e 10,17:1.

Em Chromium com Playwright, os testes passaram a 320, 390 e 1440 px. Foram conferidos foco visível, link de salto, navegação por âncora, abertura dos painéis de download por teclado, existência dos arquivos, decodificação de imagens e ausência de rolagem horizontal com os painéis abertos. [Prova de recorte central do Tally](previews/tally-recorte.png) a 550 × 500 px antes da redução, da esquerda para a direita em ordem Limiar, Caderno e Encaixe.
