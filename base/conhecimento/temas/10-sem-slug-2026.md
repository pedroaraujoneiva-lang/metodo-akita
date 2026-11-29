# Tema 10: projetos com agentes, benchmarks e método de trabalho com IA (mar–out/2026)

> Lote `10-sem-slug-2026` · 31 posts · 04/03/2026 a 29/10/2026.
> Cartões em `../posts/`. Marcação: [A] o Akita diz · [D] deduzido · [C] complemento do catalogador.
> Período em que o Akita, já com o método "Agile Vibe Coding" formado (ver tema 05-b), aplica agentes em dezenas de projetos reais (segurança, infraestrutura, mídia, emulação), mede modelos com benchmarks próprios e escreve os textos centrais sobre **como estruturar código e trabalho para agentes** (Clean Code para agentes, RAG vs contexto longo, multi-modelo).

Atalhos para os cartões (prefixo `../posts/`):
- [P717] `2026-03-04-eu-fiz-um-sistema-de-data-mining-pra-minha-namorada-influenc.md`
- [P720] `2026-03-07-crystal-e-um-wrapper-inteligente-pro-ffmpeg-feito-em-3-horas.md`
- [P721] `2026-03-07-portando-10-mil-linhas-de-python-pra-crystal-com-claude-easy.md`
- [P722] `2026-03-09-atacando-fraudes-via-email-frank-fbi.md`
- [P723] `2026-03-16-reescrevi-o-openclaw-em-rust-funcionou-frankclaw.md`
- [P724] `2026-03-27-ensinando-a-questionar-noticias-frank-investigator.md`
- [P725] `2026-03-31-migrando-meu-home-server-com-claude-code.md`
- [P726] `2026-03-31-review-minisforum-ms-s1-max-amd-ai-max-395.md`
- [P727] `2026-03-31-codigo-fonte-do-claude-code-vazou-o-que-achamos-dentro.md`
- [P728] `2026-04-01-meu-cockpit-de-sim-racing-formula-fx1.md`
- [P729] `2026-04-01-bitcoin-no-home-server-soberania-e-privacidade-com-coldcard-.md`
- [P730] `2026-04-05-testando-llms-open-source-e-comerciais-quem-consegue-bater-o.md`
- [P731] `2026-04-05-transformando-youtube-num-app-de-karaoke-frank-karaoke.md`
- [P732] `2026-04-06-rag-esta-morto-contexto-longo.md`
- [P733] `2026-04-09-20-anos-de-blog-o-ano-em-que-a-ia-finalmente-me-deixou-tradu.md`
- [P734] `2026-04-09-como-a-elevenlabs-nao-foi-morta-pelo-qwen3-tts.md`
- [P735] `2026-04-11-distrobox-de-emulacao-com-claude-code.md`
- [P739] `2026-04-18-omarchy-no-thinkpad-t14-gen-6.md`
- [P740] `2026-04-18-llm-benchmarks-parte-2-multiplos-modelos.md`
- [P741] `2026-04-19-retrogames-de-corrida-favoritos-no-distrobox.md`
- [P742] `2026-04-20-clean-code-para-agentes-de-ia.md`
- [P743] `2026-04-23-driveclub-shadps4-e-ia-como-aprender.md`
- [P744] `2026-04-24-llm-benchmarks-parte-3-deepseek-kimi-mimo.md`
- [P745] `2026-04-25-llm-benchmarks-vale-a-pena-misturar-2-modelos.md`
- [P746] `2026-05-01-omarchy-no-xlibre.md`
- [P747] `2026-05-04-llm-benchmarks-deepseek-unlocked-deepclaude.md`
- [P748] `2026-05-14-terminando-maratona-ia-sucesso-ou-fracasso.md`
- [P760] `2026-06-08-brincando-tui-llms-ratatui-bubbletea.md`
- [P762] `2026-06-11-burlando-bloqueio-api-github-brasil.md`
- [P830] `2026-10-27-llm-benchmark-para-contadores-e-advogados-experimental.md`
- [P832] `2026-10-29-brincando-de-pc-ports-com-colin-mcrae-1.md`

---

## 1. Mapa do tema

| Subtema | Posts |
|---|---|
| **Método de trabalho com agentes** (como instruir, revisar, testar, quando parar) | P742 (central), P743, P745, P748, P735, P725, P721, P723, P832, P731, P760 |
| **Estruturar código para agentes** (Clean Code, CLAUDE.md, testes headless) | P742, P727, P740, P744 |
| **LLM dentro do produto** (tool calling, prompts, consenso, anti-alucinação) | P717, P722, P724, P732, P830 |
| **RAG, busca e memória de agentes** | P732, P727 |
| **Segurança** (de apps, de agentes, de servidores) | P722, P723, P727, P729, P739, P762 |
| **Infraestrutura com agente** (servidor, desktop, notebook) | P725, P735, P739, P746, P741 |
| **Benchmarks de modelos** (código e não-código) | P730, P740, P744, P745, P747, P830 |
| **Hardware e modelos locais** | P726, P730, P744, P830 |
| **Escolha de linguagem/stack com agentes** | P720, P721, P748, P760 |
| **Pipelines de mídia com IA** (tradução, TTS, dublagem) | P733, P734, P731 |
| **Reescrever vs preservar legado** | P721, P723, P832 |
| **Aprendizado e carreira na era da IA** | P743, P748 |
| Pessoal/hobby | P728, P741, P746 |

---

## 2. Princípios recorrentes

1. **A IA acelera quem você é; ela faz o que você pede, não descobre sozinha.** O humano dá direção, faz as perguntas de segurança, decide quando parar e valida. P717, P722, P723, P743, P748, P832.
2. **XP é o jeito certo de trabalhar com agente ("Agile Vibe Coding").** Passos pequenos, teste a cada commit, CI rígido, refatoração contínua, revisão. Sem isso sai "slop". P742, P748, P727, P745.
3. **Escreva as regras para o agente.** Nenhum LLM faz DI, DRY, tipos, funções pequenas ou programação defensiva por padrão; CLAUDE.md/AGENTS.md curto e imperativo, relido a cada iteração. P742, P727, P725.
4. **Briefing inicial com as restrições do ambiente** evita a maior parte dos erros do agente (SELinux, NFS, GPU sem suporte, serviços que não leem env). P725, P735.
5. **"O código roda e usa a API real?" vale mais que contagem de arquivos/testes.** Mock de API inventada não prova nada. P730, P740, P744.
6. **Comece pelo desejo do usuário e entregue onde ele já está.** IDEA.md com as palavras do usuário; bot no Discord em vez de dashboard. P717.
7. **LLM em produto é componente falível:** prompts estruturados (nunca "o que você acha?"), dados determinísticos em volta, validação cruzada, vários modelos, fonte primária com veto, invenção como falha eliminatória. P722, P724, P830, P717.
8. **Simples primeiro:** grep antes de vector DB, SQLite antes de Postgres para app de um usuário, um modelo forte antes de orquestração, invólucro antes de reescrita. P732, P717, P745, P832.
9. **Custo total, não preço unitário:** engenheiro e operação custam mais que tokens; serviço 30x mais caro por unidade pode sair mais barato. P732, P734, P745.
10. **Segurança é processo contínuo e humano:** "como alguém abusaria disso?"; deny-all, segredos fora do código, menor privilégio, auditoria no CI. P722, P723, P729, P739.
11. **Software nunca está pronto; projeto sem usuário está morto.** O "terminei" é a 0.1. P748, P760, P731.
12. **Benchmark é ferramenta, não verdade;** faça o seu, publique método e falhas, repita rodadas. P730, P740, P744, P830.
13. **Documente tudo no repositório** (pesquisa em `docs/`, fases de investigação, prompts reescritos, runbooks). P731, P735, P743, P725.

---

## 3. Heurísticas de decisão ("Se o PM pedir X → o Akita tende a Y")

### Trabalhando com o agente
- **Começar um projeto novo** → antes de código, um CLAUDE.md/AGENTS.md com: funções 4–20 linhas, arquivos < 500, SRP, nomes únicos "grepáveis", tipos explícitos, sem duplicação, early return, erros com valor e formato esperado, comentários de porquê (não apagar os do agente), um comando único de testes, fakes nomeados para I/O externo, DI, formatador padrão, logs em JSON. (P742)
- **"Faça a feature X"** → passos pequenos, teste em cada passo, CI; revisar o diff; se o agente "otimizar" pulando etapas, corrigir. (P742, P748, P744)
- **Configurar servidor/máquina com o agente** → backup testado antes; restrições do ambiente na 1ª mensagem; "olhe o original antes de reescrever, mude só IPs/caminhos"; fases; verificações objetivas que falham cedo; ler cada arquivo gerado; confirmar todo comando destrutivo; promover o que funcionou a Ansible/script e documentar. Em produção: nunca sem revisão rigorosa. (P725, P735, P739)
- **Feature num domínio que ninguém conhece** → agente pesquisa (papers, patentes, projetos open source) e documenta em `docs/<tema>.md` antes de codar; testar em hardware real. (P731)
- **Bug difícil** → sessão zero (baseline funcionando + bug reproduzível por comando); "shotgun" para descartar categorias inteiras; documentar cada fase; se o agente entrar em loop, trocar de modelo (Claude ↔ Codex) ou abrir sessão nova; se sugerir "aceitar e documentar", avaliar se a mitigação é cara e específica demais. (P743)
- **Portar/reescrever um sistema** → se o núcleo funciona, invólucro que conserta só as bordas (P832); se precisa portar, pedir ao agente análise por etapas → plano longo por feature → uma feature por vez com teste e commit, decidir o que cortar antes (P723); "feature-parity com testes" + decisões de design explícitas (P721). Reescrever "porque sim" continua desperdício, mas a conta mudou com agentes (P721).
- **O agente produz muito código sem convergir** → parar, registrar o aprendizado, mudar de estratégia (custo afundado). (P832)
- **"Use dois modelos para economizar" (Opus planeja, barato executa)** → num projeto coeso, não: um modelo forte sozinho; delegar só tarefas independentes (mesmo refactor em 50 arquivos, traduzir 100 docs). Analogia: `await` em cadeia vs `Promise.all`. (P740, P745)
- **Tarefa em lote (traduzir/converter centenas de arquivos)** → lotes coerentes com commit por lote; instruções de voz/estilo; cache por item; considerar orquestrador + executor barato; esperar estouro de cota e 429. (P733, P734, P745)
- **"O modelo novo piorou"** → pedir prompt, repositório e contexto reproduzíveis; checar CLAUDE.md ruim ou contexto contaminado. (P740)
- **Qual stack usar com agente** → popular e convencional (Rails foi a mais suave; Flutter com atrito; Tauri e Crystal ruins na experiência dele, mai/2026); para TUI pequena, Rust ficou viável porque o LLM lida com o borrow checker, desde que se mande testar e corrigir warnings. (P748, P760; ver tensão com P720)
- **Ferramenta interna pequena** → repo próprio com testes, build automatizado, release, pacote e caminhos XDG; nada de gambiarra em `~/bin`. (P760)
- **Personalizar app de terceiros** → extensão (módulo, wrapper, config, CSS) antes de fork. (P760)

### LLM dentro do produto
- **"Chat com nossos documentos"** → busca lexical (ripgrep/FTS5/`tsvector`) + carregar arquivos inteiros + LLM filtrando e citando; ou expor `search_files`/`read_file` como ferramentas; vector DB só para bases gigantes, vocabulário muito diferente, imagem/áudio, latência crítica ou auditoria. (P732)
- **LLM que dá parecer/avalia documentos** → perguntas estruturadas e específicas, sem revelar opinião; instrução "use só o que está na entrada, marque o não verificável"; vários modelos de empresas diferentes com consenso ponderado; fonte primária com veto; validação contra dados determinísticos; invenção = falha eliminatória; revisão por segundo agente com contexto limpo; responsabilidade final humana. (P724, P722, P830)
- **Bot que consulta o banco** → tool calling com ferramentas que devolvem dados estruturados; clamp e normalização de parâmetros; data atual injetada; prompts em YAML com trechos reutilizáveis (`never_invent`, `null_vs_zero`, `json_only`). (P717)
- **Saída estruturada em lote** → schema JSON estrito (texto livre perdeu ~20% dos itens). (P734)
- **Dados sigilosos** → modelo local pode ser a única opção; com segurança operacional (acesso, criptografia, logs, telemetria, rede). (P830)

### Infra, segurança, custo
- **Jobs/coletores agendados** → idempotência (upsert por chave natural, janela de deduplicação); separar erro esperado de erro real; horários que não competem com a entrega principal. (P717)
- **Sistema que recebe entrada pública** → lista de abusos primeiro; autenticar remetente (SPF/DKIM), rate limit, pisos de risco, proteção anti-envenenamento, self-hosted se lida com dados sensíveis de terceiros. (P722)
- **Instalar agente/gateway open source popular** → auditar antes; com críticas abertas, não rodar; checklist: deny-all em shell, sem `eval`, webhooks assinados, criptografia em repouso, 0600, limites de entrada, aprovação para ferramentas destrutivas, `audit` no CI. (P723)
- **Publicar pacote/imagem** → check automático do conteúdo do artefato (sem `.map`, sem segredo). (P727)
- **Acesso remoto** → Tailscale, nunca porta 22 aberta; notebook em rede pública com hardening. (P739)
- **Servidor caseiro de containers** → MicroOS (imutável), SELinux com `label:disable` em vez de `:Z`, backups em duas camadas (snapper + restic), named volumes com backup explícito. (P725)
- **API externa dando timeout** → diagnosticar camada por camada (DNS × rota), desvio mínimo só para a ferramenta afetada (`socks5h`), fallback de proxy na própria CLI. (P762)
- **SaaS de IA vs self-hosted** → custo total; serviço pago se a operação custa horas; open source se dado sensível ou GPU ociosa. (P734)
- **Hardware para IA local** → estimar tok/s pela largura de banda; MoE quantizado; nada de offloading; GPU com banda alta para interativo; memória unificada para modelos grandes; para código complexo, local ainda não substitui o melhor modelo de nuvem (abr–mai/2026). (P726, P730, P739, P744)
- **Assinatura vs token** → uso interativo pesado: assinatura (Claude Code/Codex); automação e comparações neutras: opencode por token. (P740, P745, P748)

---

## 4. Tecnologias (com datas)

| Item | Posição do Akita | Data | Fonte |
|---|---|---|---|
| Claude Code + Opus | Ferramenta principal; Opus 4.6 preferido por comportamento mesmo com 4.7 no topo | mar–mai/2026 | P727, P740, P744, P748 |
| Codex (GPT 5.4/5.5) | Par para alternar quando o Claude entra em loop; 5.5 = mesma qualidade 40% mais barato | abr–mai/2026 | P743, P744 |
| opencode | Harness neutro para benchmark e automação | abr/2026 | P730, P740 |
| Kimi K2.6, Gemini 3.1 Pro | Tier A baratos | mai/2026 | P744 |
| GLM 5/5.1 | Recomendado em abr/05, rebaixado em abr/24 | abr/2026 | P730, P744 |
| DeepSeek V4 Pro | Só Tier A via DeepClaude | mai/2026 | P747 |
| Modelos locais (Qwen 3.5/3.6) | Hobby/lab para código; Qwen3.8 Flash-Next na RTX 5090 viável como **assistente** profissional | abr→out/2026 | P730, P744, P830 |
| GPT-6 Sol, Fable 5.1 | Referência fechada/avaliador no benchmark não-código | out/2026 | P830 |
| Ollama | Uso casual; falha em automação longa → llama.cpp + llama-swap | abr/2026 | P730 |
| Vector DB / LangChain | Evitar como padrão; "muito menos LangChain" | abr/2026 | P732 |
| ripgrep / BM25 / FTS5 | Busca padrão | abr/2026 | P732 |
| Rails 8 + SQLite + Solid Queue | Stack preferida para apps pequenos | mar/2026 | P717, P724 |
| RubyLLM | Integração LLM em Ruby | mar–abr/2026 | P717, P730 |
| Crystal | Entusiasmo para CLIs (mar) → "BEM ruim" com LLMs (mai) | mar→mai/2026 | P720, P748 |
| Rust | Sistemas (mar); TUIs com LLM (jun) | mar→jun/2026 | P720, P760 |
| ElevenLabs v3 | TTS de produção; Qwen3 TTS não é "killer" | abr/2026 | P734 |
| openSUSE MicroOS | Servidor de containers | mar/2026 | P725 |
| Distrobox + Ansible | Separar ambientes e reproduzir setup; Nix descartado para uso pessoal | abr/2026 | P735 |
| Omarchy (Hyprland) / NW-Omarchy (X11/XLibre) | Desktop; X11 só para legado | abr–mai/2026 | P739, P746 |
| Tailscale | Acesso remoto pessoal | abr/2026 | P739 |
| ai-jail | Sandbox para agentes (8/10, recomendado) | mai/2026 | P723, P748 |
| REA | Engenharia reversa com agentes (não é botão mágico) | out/2026 | P832 |

---

## 5. Evolução das opiniões

- **Reescrever/portar:** antes "perda de tempo por fetiche de linguagem" → mar/2026 "com agentes, a equação mudou" (P721) → out/2026 "código barato também barateia jogar código fora; prefira o invólucro" (P832).
- **Crystal:** mar/2026 "perfeito para CLIs" (P720) → mai/2026 "foi BEM ruim" com LLMs; easy-subtitle nota 1/10 (P748).
- **Rust:** mar/2026 "overkill para CLI" (P720) → jun/2026 "muito atraente para TUIs porque o LLM briga com o borrow checker" (P760).
- **Comentários no código:** Clean Code 2008 "comentário é smell" → abr/2026 "comentário de porquê é contexto de primeira classe; não apague os do agente" (P742).
- **Modelos:** abr/05 "só Claude e GLM funcionam" (P730) → abr/24 reauditoria: Kimi e Gemini Tier A, GLM 5.1 Tier C (P744) → mai/04 DeepSeek destravado (P747). Depois disso o autor refez tudo (benchmarks v4/v5, outros lotes).
- **Modelos locais:** abr/2026 "hobby de fim de semana" para código (P739, P744) → out/2026 "assistentes viáveis" em contabilidade/Direito numa RTX 5090, mas não autônomos (P830).
- **Tuning de emuladores:** "talvez a graça estivesse no tuning" → "cansei; quero jogar" (P735).
- **Multi-modelo:** abr/18 "modelo não delega; não configure subagente placebo" (P740) → abr/25 confirma com delegação forçada; exceção para quem satura cota (P745) → mai/04 "subagente registrado melhorou +5" (P747, sinal fraco).

---

## 6. Contradições e tensões

- **Subagente "placebo":** P740 diz para não configurar subagente que nunca roda; P747 registra +5 pontos com subagente registrado e não invocado. Ambos admitem amostra de 1. Leitura: não configure esperando ganho.
- **Harness piora o Opus?** P740/P744 sugerem que o Claude Code degrada a correção do Opus (contexto de 6–11 M tokens); P747 diz que é específico do Opus. Ao mesmo tempo ele recomenda Claude Code + Max para 99% do uso interativo. Leitura: benchmark one-shot ≠ uso diário iterativo.
- **"Desligue o IDE, não edite à mão"** (P745) vs **"revise commit a commit"** (P748) e "leia cada compose antes de aplicar" (P725): não editar ≠ não revisar.
- **Crystal** elogiado (P720) e depois condenado (P748); a escolha de linguagem para agentes depende de quanto material de treino existe.
- **Contexto dos modelos:** P742 diz Opus 200k; P732 diz Opus 4.6 com 1M.
- **Assinatura vs automação:** "não pague por token" (P748) convive com o uso de API por token em pipelines e benchmarks (P734, P740).
- **Frank Investigator** (P724) apresenta método "sem opinião do operador", mas os exemplos trazem forte opinião política do autor.

---

## 7. O que está datado (e o substituto)

| Ideia/dado | Por quê | Substituto |
|---|---|---|
| Rankings de abr–mai/2026 (P730, P740, P744, P745, P747) | Modelos substituídos | Benchmarks v4/v5 do mesmo autor (jul–nov/2026, outros lotes), ex.: `2026-11-20-llm-benchmark-v5-...` |
| "Opus 4.6 é a escolha diária" | Gerações posteriores (em nov/2026 ele cita Gemini 4 Neon, Opus 5.5, GPT-6.2) | Cartão do benchmark v5 |
| GPT-4o/Grok 4 no Frank FBI (P722); Sonnet 4.6/GPT-5.4/Gemini 3.1 no Frank Investigator (P724) | Modelos antigos | Trocar pelos atuais; a arquitetura de consenso continua |
| Bug de `reasoning_content` no opencode (P745) | Corrigido com `interleaved` (PR #24146) | Config descrita em P747 |
| Bloqueio de `api.github.com` (P762) | Evento de jun/2026 | Método de diagnóstico continua |
| Preços e limites de cota citados | Mudam a cada trimestre | Conferir na hora |
| Flags ROCm para gfx1151, bug de tensor > 2 GB (P725, P726) | Versões de ROCm/Ollama | Conferir versões atuais |

---

## 8. Índice

| n | Data | Título | URL | Cartão | Situação 2026 |
|---|---|---|---|---|---|
| 717 | 04/03/2026 | Eu Fiz um Sistema de Data Mining pra Minha Namorada Influencer | https://akitaonrails.com/2026/03/04/eu-fiz-um-sistema-de-data-mining-pra-minha-namorada-influencer-dicas-e-truques/ | completo | Atual |
| 720 | 07/03/2026 | Crystal e um wrapper inteligente pro FFmpeg (easy-ffmpeg) | https://akitaonrails.com/2026/03/07/crystal-e-um-wrapper-inteligente-pro-ffmpeg-feito-em-3-horas-easy-ffmpeg/ | completo | Atual |
| 721 | 07/03/2026 | Portando 10 Mil Linhas de Python pra Crystal (easy-subtitle) | https://akitaonrails.com/2026/03/07/portando-10-mil-linhas-de-python-pra-crystal-com-claude-easy-subtitle/ | completo | Atual |
| 722 | 09/03/2026 | Atacando fraudes via email (Frank FBI) | https://akitaonrails.com/2026/03/09/atacando-fraudes-via-email-frank-fbi/ | completo | Atual |
| 723 | 16/03/2026 | Reescrevi o OpenClaw em Rust (FrankClaw) | https://akitaonrails.com/2026/03/16/reescrevi-o-openclaw-em-rust-funcionou-frankclaw/ | completo | Atual |
| 724 | 27/03/2026 | Ensinando a questionar notícias (Frank Investigator) | https://akitaonrails.com/2026/03/27/ensinando-a-questionar-noticias-frank-investigator/ | completo | Atual |
| 725 | 31/03/2026 | Migrando meu Home Server com Claude Code | https://akitaonrails.com/2026/03/31/migrando-meu-home-server-com-claude-code/ | completo | Atual |
| 726 | 31/03/2026 | Review: Minisforum MS-S1 Max (AI Max+ 395) | https://akitaonrails.com/2026/03/31/review-minisforum-ms-s1-max-amd-ai-max-395/ | completo | Atual |
| 727 | 31/03/2026 | O código fonte do Claude Code vazou | https://akitaonrails.com/2026/03/31/codigo-fonte-do-claude-code-vazou-o-que-achamos-dentro/ | completo | Atual |
| 728 | 01/04/2026 | Meu Cockpit de Sim Racing - Formula FX1 | https://akitaonrails.com/2026/04/01/meu-cockpit-de-sim-racing-formula-fx1/ | curto | Pessoal |
| 729 | 01/04/2026 | Bitcoin no Home Server (Coldcard, Sparrow, Fulcrum) | https://akitaonrails.com/2026/04/01/bitcoin-no-home-server-soberania-e-privacidade-com-coldcard-sparrow-e-fulcrum/ | completo | Atual |
| 730 | 05/04/2026 | Testando LLMs Open Source e Comerciais | https://akitaonrails.com/2026/04/05/testando-llms-open-source-e-comerciais-quem-consegue-bater-o-claude-opus/ | completo | Superado |
| 731 | 05/04/2026 | Transformando YouTube num App de Karaoke (Frank Karaoke) | https://akitaonrails.com/2026/04/05/transformando-youtube-num-app-de-karaoke-frank-karaoke/ | completo | Atual |
| 732 | 06/04/2026 | RAG Está Morto? Contexto Longo, Grep... | https://akitaonrails.com/2026/04/06/rag-esta-morto-contexto-longo/ | completo | Atual |
| 733 | 09/04/2026 | 20 Anos de Blog: Traduzindo Tudo pra Inglês | https://akitaonrails.com/2026/04/09/20-anos-de-blog-o-ano-em-que-a-ia-finalmente-me-deixou-traduzir-tudo/ | completo | Atual |
| 734 | 09/04/2026 | Como a ElevenLabs Não Foi Morta pelo Qwen3 TTS | https://akitaonrails.com/2026/04/09/como-a-elevenlabs-nao-foi-morta-pelo-qwen3-tts/ | completo | Atual |
| 735 | 11/04/2026 | Distrobox de Emulação com Claude Code | https://akitaonrails.com/2026/04/11/distrobox-de-emulacao-com-claude-code/ | completo | Atual |
| 739 | 18/04/2026 | Omarchy no Thinkpad T14 Gen 6 | https://akitaonrails.com/2026/04/18/omarchy-no-thinkpad-t14-gen-6/ | completo | Atual |
| 740 | 18/04/2026 | LLM Benchmarks Parte 2: Múltiplos Modelos | https://akitaonrails.com/2026/04/18/llm-benchmarks-parte-2-multiplos-modelos/ | completo | Superado |
| 741 | 19/04/2026 | Retrogames de Corrida Favoritos no Distrobox | https://akitaonrails.com/2026/04/19/retrogames-de-corrida-favoritos-no-distrobox/ | curto | Pessoal |
| 742 | 20/04/2026 | Clean Code pra Agentes de IA | https://akitaonrails.com/2026/04/20/clean-code-para-agentes-de-ia/ | completo | Atual |
| 743 | 23/04/2026 | Driveclub e shadPS4: Como Aprender | https://akitaonrails.com/2026/04/23/driveclub-shadps4-e-ia-como-aprender/ | completo | Atemporal |
| 744 | 24/04/2026 | Benchmark de LLMs pra Coding (Maio 2026) | https://akitaonrails.com/2026/04/24/llm-benchmarks-parte-3-deepseek-kimi-mimo/ | completo | Superado |
| 745 | 25/04/2026 | Vale a Pena Misturar 2 Modelos? (Planner + Executor) | https://akitaonrails.com/2026/04/25/llm-benchmarks-vale-a-pena-misturar-2-modelos/ | completo | Superado (números) |
| 746 | 01/05/2026 | NW-Omarchy: Omarchy pro X11 com XLibre | https://akitaonrails.com/2026/05/01/omarchy-no-xlibre/ | curto | Atual |
| 747 | 04/05/2026 | DeepSeek Destravado! Use DeepClaude | https://akitaonrails.com/2026/05/04/llm-benchmarks-deepseek-unlocked-deepclaude/ | completo | Superado |
| 748 | 14/05/2026 | Terminando Minha Maratona de IA | https://akitaonrails.com/2026/05/14/terminando-maratona-ia-sucesso-ou-fracasso/ | completo | Atual |
| 760 | 08/06/2026 | Brincando de TUI com LLMs - Ratatui+Bubbletea | https://akitaonrails.com/2026/06/08/brincando-tui-llms-ratatui-bubbletea/ | completo | Atual |
| 762 | 11/06/2026 | Burlando o bloqueio à API do GitHub no Brasil | https://akitaonrails.com/2026/06/11/burlando-bloqueio-api-github-brasil/ | completo | Datado |
| 830 | 27/10/2026 | LLM Benchmark para Contadores e Advogados | https://akitaonrails.com/2026/10/27/llm-benchmark-para-contadores-e-advogados-experimental/ | completo | Atual |
| 832 | 29/10/2026 | Brincando de PC Ports com Colin McRae 1 | https://akitaonrails.com/2026/10/29/brincando-de-pc-ports-com-colin-mcrae-1/ | completo | Atual |
