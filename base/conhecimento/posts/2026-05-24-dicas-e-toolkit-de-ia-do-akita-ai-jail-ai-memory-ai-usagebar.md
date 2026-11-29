# Dicas e Toolkit de IA do Akita: ai-jail, ai-memory, ai-usagebar

- **Fonte:** https://akitaonrails.com/2026/05/24/dicas-e-toolkit-de-ia-do-akita-ai-jail-ai-memory-ai-usagebar/
- **Data:** 24/05/2026 · **Tipo:** ensaio + guia prático (síntese de 600+ horas com agentes)
- **Situação em 2026:** Atual · é o resumo mais recente e consolidado do fluxo de trabalho dele com agentes neste lote; os modelos citados (Opus 4.7, GPT 5.5) envelhecem, o método não.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Depois de 600+ horas, o conselho é chato e prático: use só Claude Code, Codex ou OpenCode com os melhores modelos em planos de assinatura, cerque o agente com sandbox + Git + backup, peça refatoração e auditoria explicitamente, prototipe descartável em `experiments/`, documente decisões em `docs/`, automatize o deploy e decida com dados, não com opinião.

## Quando a LLM deve consultar este cartão
- Montar o ambiente e o fluxo de trabalho do PM com agentes do zero.
- Escolher agente e modelo de LLM para programar.
- Definir quando pedir refatoração, testes e auditoria de segurança.
- Decidir entre bibliotecas/modelos/arquiteturas (experimentos A/B).
- Configurar deploy, segredos (.env) e backups.
- Revisar PRs/issues de contribuidores com o agente.

## Regras práticas
**Ferramentas e modelos**
1. Foque em um destes: Claude Code, Codex ou OpenCode. Não colecione agentes, wrappers e orquestradores. [A]
2. Para programação pesada diária, use os melhores modelos (em mai/2026: Opus 4.7 e GPT 5.5) via planos de assinatura (Pro/Plus/Max), muito mais baratos que pagar por token. Ele alterna Claude e Codex por causa dos limites dos planos, não por "arquitetura multiagente". [A]
3. DeepSeek v4, Kimi 2.6 e modelos locais são usáveis e mais baratos, mas tropeçam em continuidade, refatoração longa, testes e visão do projeto inteiro; não servem como fluxo principal. [A]
4. Não monte pipelines com vários LLMs em paralelo (planejador + executor + revisor + juiz): aumentam custo, latência e erro sem ganho que pague. [A]

**Segurança e recuperação**
5. Para trabalho de baixo risco (testes, markdown, refatoração local) ele abre o agente direto; para autonomia total, roda o agente com permissões puladas DENTRO do ai-jail (filesystem do host só leitura, só o projeto com escrita). [A]
6. Sandbox não é VM: para workload hostil de verdade, use VM descartável. [A]
7. Tenha camadas de backup: snapshots Btrfs, restic para NAS, cópia offsite, Git remoto com push frequente, segredos num cofre (Bitwarden/Vaultwarden). Pior caso realista: clonar de novo. [A]
8. O risco mais comum não é o agente apagar tudo; é você vazar segredo no Git. Antes de push: `git status`, `git diff --cached`; esconda `.env` (ai-jail `--mask .env`). Se vazar: peça ao agente para limpar o histórico, force push, confira e **rotacione a chave**. [A]
9. Quando o agente pedir confirmação para algo destrutivo, leia antes de dizer sim; "modo zumbi" é culpa do usuário. [A]
10. Ao mexer no próprio host (configs do sistema), não use sandbox; leia comandos e diffs e aprove devagar. [A]

**Qualidade de código**
11. No início do projeto/feature, instrua: boas práticas da linguagem, evitar duplicação, modularizar só onde faz sentido, testes unitários para toda feature nova, Clean Code, nada de abstração antes da hora. [A]
12. Depois de feature grande ou horas de trabalho, peça uma reavaliação: apagar código morto, refatorar duplicações, adicionar testes faltantes, remover números mágicos, quebrar módulos grandes, não mudar comportamento sem teste. [A]
13. Antes de release, peça auditoria de sanidade: vazamento de segredos, permissões perigosas, comandos destrutivos, path traversal, `unwrap` desnecessário, falta de validação; rode com Claude e depois com Codex, porque cada um acha coisas diferentes. Não garante segurança, remove erro besta. [A]

**Decisão e documentação**
14. Antes de escolher biblioteca/framework/modelo/serviço, crie protótipos descartáveis em `experiments/`, faça A/B, e documente em `docs/decision-<x>-vs-<y>.md` (resultado, custo, latência, qualidade, recomendação). Depois pode apagar `experiments/`; o documento fica. [A]
15. Documente tudo em markdown: por que PostgreSQL e não SQLite, por que Docker multi-stage, por que Cloudflare Tunnel, por que aquele sysctl. Escrever ficou quase grátis. [A]
16. Informação que precisa sobreviver com garantia vai para `docs/` no repositório; memória automática (ai-memory) é para contexto transitório e handoff. [A]
17. Em domínio que você não entende (ex.: shaders, renderização), estude junto; se você não consegue verificar a explicação, está aceitando "chute bonito". [A]
18. Quando a direção está errada, insistir no mesmo prompt cava o buraco: reduza escopo, isole o problema, crie teste, troque de estratégia. [A]

**Operação**
19. Todo projeto que importa tem deploy automatizado (`bin/deploy`: build da imagem Docker, push, troca no servidor, migração, healthcheck). Se depende de ritual manual, você para de manter. [A]
20. Use o agente para tarefas administrativas (SSH no servidor, redeploy, GitHub Actions, assinatura de binário, Homebrew tap) e depois peça "documente o que foi feito e por quê". [A]
21. Use o agente para revisar PRs e issues: ler o diff, compilar, rodar testes, adicionar teste, rebase, mergear, responder o contribuidor. Não é para desligar o cérebro. [A]
22. Decida com dados reproduzíveis (ele mantém o llm-coding-benchmark); "pra mim funciona" é anedota. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Ferramenta ajuda, engenharia ganha | XP, testes, CI, refatoração, deploy | mai/2026 | Sim |
| Opus 4.7 e GPT 5.5 são a régua de custo-benefício | Benchmarks próprios + planos subsidiados | mai/2026 | Datado (modelos mudam) |
| Histórias de "agente apagou meu home" são exageradas | 600+ horas sem incidente irrecuperável; agentes pedem confirmação | mai/2026 | Experiência dele; não elimina o risco [C] |
| Agente com permissões puladas dentro do sandbox é o melhor equilíbrio | Sem fricção dentro, cerca fora | mai/2026 | Sim |
| Projetos `frank-*` são provas de conceito, não produtos 1.0 | Laboratório de vibe coding (exceção: FrankMD) | mai/2026 | Sim |
| Multi-LLM em paralelo não compensa | Benchmark de 25/04/2026 | mai/2026 | Sim, segundo os dados dele |
| Escrever posts: despeja ideias, Claude escreve consultando posts/projetos, ele edita | Gasta energia no que importa | mai/2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Code / Codex / OpenCode | Agentes de código | Escolha um como base | Colecionar dezenas | Linux/macOS | Atual |
| Opus 4.7, GPT 5.5 | Modelos principais | Programação pesada diária | — | Planos de assinatura | Atual em mai/2026 |
| DeepSeek v4, Kimi 2.6, modelos locais | Alternativas baratas | Casos pontuais, estudo | Fluxo principal | — | Atual |
| Gemini CLI, Cursor, Windsurf, Crush, OpenClaw, Pi, Aider | Outros agentes | — | "Esquece OpenClaw ou Pi pra programação do dia a dia" | — | — |
| ai-jail | Sandbox (bwrap + Landlock; sandbox-exec) | Autonomia do agente | Mexer no host; workload hostil (use VM) | Linux/macOS | Atual |
| ai-memory | Memória e handoff entre agentes | Quem alterna agentes | Como doc canônica | Docker | Beta |
| ai-usagebar | Consumo dos planos | Saber quando trocar de agente | — | Linux (Waybar) ou TUI | Atual |
| ghpending | Digest de issues/PRs | Muitos repositórios | — | Linux/macOS | Atual |
| Btrfs, restic, NAS, AWS Glacier, Gitea, Bitwarden/Vaultwarden | Backup e segredos | Sempre | — | Linux | Atual |
| llm-coding-benchmark | Benchmark próprio de LLMs para código | Decidir modelo com dados | — | — | Atual |

## Receitas e comandos
```bash
ai-jail claude --dangerously-skip-permissions     # o post escreve "--dangerously-allow-permissions"; ver Correções
ai-jail codex --dangerously-bypass-approvals-and-sandbox
ai-jail --mask .env claude                        # esconder arquivo sensível dentro do projeto
git status && git diff --cached                   # sempre antes de push
```
Prompts que ele usa (paráfrase):
- Início: "Use as boas práticas de <linguagem>. Evite duplicação. Modularize só onde fizer sentido. Teste unitário para toda feature nova. Clean Code. Nenhuma abstração antes de precisar."
- Depois de feature grande: "Reavalie com calma. Apague código morto, refatore duplicações, adicione testes faltantes, remova números mágicos, veja módulos grandes demais. Não mude comportamento sem teste."
- Antes de release: "Auditoria de sanidade: segredos vazados, permissões perigosas, comandos destrutivos, path traversal, unwraps, falta de validação."
- Decisão: "Antes de escolher entre A e B, crie protótipo descartável em `experiments/` para A/B e documente em `docs/` resultado, custo, latência, qualidade e recomendação."
- Operação: "Documente o que foi feito e por que foi feito."
- PRs: "Cheque os PRs abertos, revise, compile, rode testes, adicione teste se faltar, rebase se precisar, mergeie e feche."

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar qual IA usar para programar: um agente principal (Claude Code), o melhor modelo disponível num plano de assinatura, e um segundo (Codex) para destravar e para quando o limite acabar. [A]
- Se o PM quiser comparar duas bibliotecas/modelos: protótipo descartável + documento de decisão com números. [A]
- Se terminar uma feature grande: rodada explícita de refatoração e testes antes de seguir. [A]
- Se for publicar uma versão: auditoria de segurança com dois modelos. [A]
- Se uma tarefa operacional for repetida: automatizar em `bin/deploy` ou script e documentar. [A]
- Se alguém disser "mas o modelo X é melhor": pedir dados reproduzíveis. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** o checklist é o melhor resumo operacional do lote e deve guiar o fluxo da LLM com o PM.
- **Concordo em parte:** abrir o agente sem sandbox para "coisas de baixo risco" depende de saber julgar o risco; para o PM, que não sabe, é mais seguro manter o sandbox sempre ligado. [D]
- **Discordo / alternativa:** "nunca tive incidente" é viés de sobrevivência de um usuário experiente; a regra de março (nunca pular permissões fora de sandbox) é mais segura como padrão para o PM. [C]

## Correções
| No original | Correto |
|---|---|
| `ai-jail claude --dangerously-allow-permissions` | A flag do Claude Code é `--dangerously-skip-permissions` (como ele mesmo escreve no post de 01/03/2026); confira com `claude --help` |

## Termos explicados para o PM
- **Plano subsidiado:** assinatura mensal com limite de uso, mais barata que pagar por token.
- **Snapshot Btrfs:** "foto" instantânea do disco para voltar no tempo.
- **restic:** programa de backup incremental e criptografado.
- **Rotacionar chave:** gerar uma senha/token novo e invalidar o vazado.
- **Healthcheck:** verificação automática de que o serviço subiu e responde.
- **Path traversal:** ataque que usa `../` para acessar arquivos fora da pasta permitida.

## Ligações
- ai-jail (01/03/2026): https://akitaonrails.com/2026/03/01/ai-jail-sandbox-para-agentes-de-ia-de-shell-script-a-ferramenta-real/
- ai-memory (23/05/2026): https://akitaonrails.com/2026/05/23/criei-sistema-memoria-agentes-codigo-ai-memory/
- ai-usagebar (24/05/2026): https://akitaonrails.com/2026/05/24/criei-widget-waybar-omarchy-monitorar-uso-llms-ai-usagebar/
- ghpending (23/05/2026): https://akitaonrails.com/2026/05/23/criei-cli-pra-checar-pendencias-github-ghpending/
- Por que as LLMs não te dão o resultado esperado (15/04/2026): https://akitaonrails.com/2026/04/15/como-falar-com-o-claude-code-efetivamente/
- Fora do lote, citados: Clean Code para agentes de IA (20/04/2026) https://akitaonrails.com/2026/04/20/clean-code-para-agentes-de-ia/ · RAG está morto? (06/04/2026) https://akitaonrails.com/2026/04/06/rag-esta-morto-contexto-longo/ · LLM Benchmarks: vale misturar 2 modelos? (25/04/2026) https://akitaonrails.com/2026/04/25/llm-benchmarks-vale-a-pena-misturar-2-modelos/ · Terminando a maratona de IA (14/05/2026) https://akitaonrails.com/2026/05/14/terminando-maratona-ia-sucesso-ou-fracasso/
