# Vibe Code: Do Zero à Produção em 6 DIAS | The M.Akita Chronicles

- **Fonte:** https://akitaonrails.com/2026/02/16/vibe-code-do-zero-a-producao-em-6-dias-the-m-akita-chronicles/
- **Data:** 16/02/2026 · **Tipo:** relato de projeto + metodologia
- **Situação em 2026:** Atual · é a formulação mais madura do método dele: "Senior Agile Vibe Coder" = Extreme Programming com o agente.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Em 6 dias e 201 commits do Claude Code ele pôs em produção newsletter, blog, podcast com voz clonada (Qwen3-TTS) e bot de Discord, com 1:1 de linhas de teste por código e testes de integração ponta a ponta; o "já funciona" veio em 2 dias, e os outros 4 foram deploy, testes e ajustes. Vibe coding certo é Extreme Programming.

## Quando a LLM deve consultar este cartão
- Definir o método de trabalho entre o PM e o agente em qualquer projeto.
- Planejar o caminho do protótipo à produção.
- Explicar ao PM os papéis dele (produto, tech lead, QA).

## O método (Extreme Programming com IA)
1. **Pair programming:** o agente planeja primeiro e diz tudo o que vai fazer antes de começar; o humano revisa e ajusta o plano; só então libera; acompanha a execução e pede ajustes no fim. [A]
2. **TDD:** toda funcionalidade vem com testes unitários; todo bug corrigido ganha teste de regressão. [A]
3. **Integração contínua:** ao terminar cada tarefa, roda o script de CI; na branch principal só entram commits com testes passando, para poder reverter a qualquer ponto. [A]
4. **Small releases:** um commit por tarefa bem descrito (o Claude separa tarefas em commits distintos, sem `git add .`); subir produção cedo e seguir testando em produção e localmente. [A]
5. **Coding standard:** comece com o mínimo de requisitos técnicos e mande refatorar "do seu jeito" várias vezes. [A]
6. Trate o agente como um programador humano esforçado que erra muito mas obedece ordens explícitas, diretas, claras e sem ambiguidade; o humano é gerente de produto, tech lead e QA, os três. [A]

## Regras práticas
1. Antes de codar, escreva um documento curto com a visão do produto e as partes do sistema (ele fez um gist). [A]
2. Reduza a fricção do uso: em vez de painel admin, um bot no canal que você já usa (Discord). [A]
3. Discuta a arquitetura de infraestrutura com o agente até ter um guia de deploy que você consegue seguir e que bate com o que faria sozinho. [A]
4. Planeje contingências de produção antes do deploy; então o deploy é fácil (1 dia). [A]
5. Gaste a maior parte do tempo testando, criando testes de integração, exercitando cada etapa várias vezes, refatorando e jogando fora o que os testes mostraram ruim. É a parte que todo vibe coder pula. [A]
6. Revise segurança e cobertura com mais de um agente (Claude Code e Codex), várias vezes, e ainda revise você mesmo: nenhum acha tudo. [A]
7. Proteja com Cloudflare o que der; deploy automatizado (Kamal); dados pessoais cifrados no banco (AES-256); sem rastreadores; foco em privacidade e LGPD. [A]
8. Corte custos com infraestrutura sob demanda (GPU serverless que liga só para gerar o áudio, modelos num volume de rede). [A]
9. O formato da especificação (spec-driven, user story) importa pouco; o que importa é a clareza do texto. Quem não sabe escrever não obtém boa resposta. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "O que funciona mesmo é Senior Agile Vibe Coder" | 6 dias, ~150 "user stories" | Fev/2026 | Sim |
| Uma equipe humana teria posto em produção em estado pior | Disciplina de testes | Fev/2026 | Opinião |
| Projeto não será aberto; é customizado ao fluxo dele | — | 2026 | — |
| Tech youtubers deveriam lançar um projeto completo em produção por vídeo | — | 2026 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Rails 8 | Sistema principal | — | — | — | Atual |
| Claude Code + Codex | Desenvolvimento e revisão | — | — | — | Atual |
| Qwen3-TTS + LoRA de voz | Podcast com voz dele | — | — | PyTorch, RunPod serverless | Atual |
| Hugo/Hextra | Blog | — | — | — | Atual |
| Discord bot | Interface de administração | Quando o dono já vive no Discord | — | — | Atual |
| Kamal, Cloudflare | Deploy e proteção | — | — | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir uma funcionalidade, ele pediria ao agente um plano, revisaria, e só depois mandaria executar com testes e CI. [A]
- Se o PM disser "já funciona, publica", ele lembraria que funcionar é ~1/3 do trabalho e exigiria testes de integração e deploy planejado. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** este é o método recomendado para a LLM seguir com o PM.
- **Concordo em parte:** "100% de cobertura" e "1:1" são métricas de quantidade; o que vale é testar caminhos importantes e erros [C].

## Termos explicados para o PM
- **Extreme Programming (XP):** método ágil com pares, testes primeiro, integração contínua e entregas pequenas.
- **TDD:** escrever (ou exigir) o teste junto/antes do código.
- **CI:** rodar automaticamente todos os testes a cada mudança.
- **Teste de regressão:** teste que garante que um bug corrigido não volta.
- **Serverless:** servidor que só liga (e cobra) quando há trabalho.

## Ligações
- Enviando Emails sem Spammar · https://akitaonrails.com/2026/02/17/enviando-emails-sem-spammar-bastidores-do-the-m-akita-chronicles/
- Testes de Integração em MonoRepo · https://akitaonrails.com/2026/02/20/testes-de-integracao-em-monorepo-bastidores-do-the-m-akita-chronicles/
- Vibe Code: FrankMD Parte 2 · https://akitaonrails.com/2026/02/01/vibe-code-fiz-um-editor-de-markdown-do-zero-com-claude-code-frankmd-parte-2/
