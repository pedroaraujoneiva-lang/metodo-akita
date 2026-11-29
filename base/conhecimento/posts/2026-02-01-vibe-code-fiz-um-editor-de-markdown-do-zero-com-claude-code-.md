# Vibe Code: Fiz um Editor de Markdown do zero com Claude Code (FrankMD) PARTE 1

- **Fonte:** https://akitaonrails.com/2026/02/01/vibe-code-fiz-um-editor-de-markdown-do-zero-com-claude-code-frankmd-part-1/ · código: https://github.com/akitaonrails/FrankMD
- **Data:** 01/02/2026 · **Tipo:** post (apresentação de produto)
- **Situação em 2026:** Atual · descreve o produto; o processo está na Parte 2.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita
- **Nota de arquivo:** a Parte 1 e a Parte 2 têm o mesmo início de slug; este arquivo é a **Parte 1**; a Parte 2 está em `2026-02-01-vibe-code-fiz-um-editor-de-markdown-do-zero-com-claude-code--parte-2.md`.

## Em uma frase
O FrankMD é um editor de Markdown self-hosted em Rails 8, feito 100% com Claude Code em ~3 dias, desenhado para resolver dores concretas do fluxo de blog dele (imagens para S3, tabelas, vídeos, preview, Hugo, revisão por IA), "suficiente", não "tudo".

## Quando a LLM deve consultar este cartão
- O PM quer construir uma ferramenta pessoal/interna para o próprio fluxo de trabalho.
- Definir escopo a partir de dores concretas do usuário.
- Exemplos de funcionalidades com IA embutida (revisão gramatical com diff, geração de imagem).

## Regras práticas
1. Comece listando as dores concretas do fluxo atual (passos manuais repetidos, erros frequentes) e transforme cada uma em funcionalidade. [A, pela estrutura do post]
2. Escopo é "o suficiente para mim", não substituir o VS Code. [A]
3. Funcionalidade de IA "segura": mandar o texto ao LLM com instrução para só corrigir gramática/ortografia, sem reescrever, e devolver um diff para aceitar, editar ou cancelar. [A]
4. Torne o LLM configurável (Ollama local, OpenAI, Anthropic, OpenRouter) por variáveis de ambiente/arquivo. [A]
5. Escolha a plataforma pensando na distribuição: Rails impediu empacotar em Electron depois; ele resolveu com Docker + uma função de shell (`fed .`). [A]
6. Use a própria ferramenta para validar (ele escreveu o post nela). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Rails 8 escolhido "pra me desenferrujar e porque gosto" | — | Fev/2026 | Opinião |
| Deveria ter feito em Node para poder usar Electron | Virou app de desktop no meio do caminho | Fev/2026 | Lição de arquitetura [D] |
| Editores de texto são escopo muito documentado, por isso o Claude foi bem; "não se impressionem demais" | — | 2026 | Sim |
| Grammarly no navegador basta; botão de IA foi extra | — | 2026 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Rails 8 + Hotwire/Stimulus + Tailwind | Web app sem banco (arquivos) | App pessoal | App que precisa virar desktop (Electron) | Docker | Atual |
| AWS S3 | Hospedar imagens do blog | — | — | — | Atual |
| Nano Banana (Gemini) | Gerar imagens | — | — | API | Atual |
| Hugo/Hextra | Blog estático | — | — | — | Atual |
| Omarchy (temas) | Ambiente dele | — | — | Linux | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser uma ferramenta interna, ele perguntaria quais passos manuais doem mais e começaria por eles. [D]
- Se a ferramenta usar IA para mexer no texto do usuário, ele mostraria diff e pediria confirmação. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** escopo guiado por dor real, IA com diff e confirmação.
- **Concordo em parte:** "sem autenticação porque é self-hosted" só vale em rede privada protegida (ele usa Cloudflare Zero Trust em outros posts).

## Termos explicados para o PM
- **Self-hosted:** você roda o sistema no seu próprio servidor.
- **Front matter:** cabeçalho de metadados no topo de um arquivo Markdown (título, data, tags).

## Ligações
- FrankMD Parte 2 (processo) · https://akitaonrails.com/2026/02/01/vibe-code-fiz-um-editor-de-markdown-do-zero-com-claude-code-frankmd-parte-2/
