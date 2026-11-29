# Tema 06 (parte A): IA, agentes de código e benchmarks — jun a out/2026

Lote de 44 posts (n 758 a 819), de 01/06/2026 a 13/10/2026. É o período mais recente do acervo e o mais importante para uma LLM que programa com um PM: como o Akita trabalha com agentes no dia a dia, como revisa, testa, protege a máquina, guarda memória, escolhe modelos e lê benchmarks.

Marcação: [A] o Akita diz · [D] deduzido · [C] complemento. Os cartões estão em `../posts/`.

---

## 1. Mapa do tema

| Subtema | Posts (cartões) |
|---|---|
| **Fluxo de trabalho com agentes** (como instrui, revisa, publica) | 2026-06-05 controvérsia IA em open source (prompts de revisão de PR) · 2026-06-24 por que LLMs vão falhar na empresa · 2026-08-18 hot take harness/loop/graph · 2026-09-17 minhas skills · 2026-09-22 façam mais deploy · 2026-10-12 competente o suficiente · 2026-10-13 livro (projeto multiagente) |
| **Segurança ao rodar agentes** | 2026-07-11 precauções contra agentes apagarem coisas · 2026-07-25 ai-jail / docker.sock · 2026-09-09 propaganda (incidente Hugging Face) · 2026-09-22 pseudo-TechCrunch (phishing OAuth) |
| **Memória de agentes** | 2026-06-14 ai-memory arquitetura emergente · 2026-06-16 Karpathy wiki + Hermes · 2026-07-20 ai-memory run · 2026-09-02 ai-memory 2.0 |
| **Arquitetura e processo de software** | 2026-06-14 arquitetura emergente · 2026-06-24 ciclo curto · 2026-08-18 contra SDD · 2026-09-22 deploy · 2026-10-11 linguagens |
| **Benchmarks de LLM (série)** | v1: 2026-06-01, 06-11, 06-14, 07-01, 07-09, 07-17, 07-25 · leitura: 07-19 · v2: 07-30, 08-15, 08-22 · v4: 09-15 parte 1 e 2, 09-23 (Opus 5.5/GPT 6), 09-23 e 09-30 (Genesys PI) |
| **Escolha de modelo, assinatura e custo** | 2026-07-09 (cache-read, fronteira de valor) · 07-17 (planos Kimi) · 07-25 · 07-30 · 09-15 parte 1 (assinatura vs token) · 09-16 (não otimizar token) · 09-23 (migrar ou não) |
| **Limites das LLMs** | 2026-09-07 NES→SMS (oráculo) · 2026-09-28 limites · 2026-10-12 síntese · 2026-10-13 engenharia reversa |
| **Classificadores / modelos de decisão** | 2026-09-16 TypeSafe · 2026-10-03 hype do Jev · 2026-10-10 qual classificador é melhor |
| **Linguagens e ferramentas** | 2026-09-19 Bend 2 · 2026-10-11 linguagens melhores para LLM? · 2026-07-25 Docker vs Podman |
| **Mercado, marketing e atribuição** | 2026-06-11 novela da Anthropic · 2026-06-15 Rio 3.5 · 2026-08-16 watermark · 2026-09-09 propaganda · 2026-09-23/30 Genesys PI · 2026-09-17 clima (pessoal) |
| **Projetos pessoais feitos com IA** | 2026-07-06 Frank GO · 2026-07-12 probleminhas do dia a dia · 2026-09-07 NES→SMS |

---

## 2. Princípios recorrentes

1. **"IA é um espelho": amplifica o engenheiro e o relaxado.** Sem saber pedir, validar e decidir, o agente devolve "slop". [A] — 06-05, 06-24, 10-12, 10-13.
2. **O agente investiga, o humano decide.** Revisão hostil automatizada + aprovação humana; "o dedo que aperta produção tem CPF". [A] — 06-05, 07-11, 09-17, 09-22.
3. **Teste é a alavanca, não linguagem nem compilador.** Testes fornecidos melhoraram modelos fracos; erros que sobram são de invariante de domínio; todo bug vira teste de regressão. [A] — 10-11, 09-17, 07-01, 07-09.
4. **Dê um oráculo.** Sem referência ou verificador objetivo o agente gira em "força bruta direcionada". [A] — 09-07, 09-28, 10-12.
5. **Agente simples > orquestração.** Um modelo forte num loop com testes e memória bate comitês de agentes; orquestração só para trabalho paralelo independente. [A] — 08-18, 10-12.
6. **Software emerge do uso; arquitetura não se planeja inteira.** Comece com "um só de tudo", abstraia quando o padrão aparecer, jogue código fora sem culpa. [A] — 06-14, 06-24, 08-18, 10-11.
7. **Desconfiança vira engenharia.** YOLO mode só com sandbox, snapshots, backup externo e agente fora de produção. [A] — 07-11, 07-25, 07-20.
8. **Memória do projeto é sua; modelo e harness são alugados.** Wiki markdown curta, com evidência, independente do fornecedor. [A] — 06-16, 07-20, 09-02, 08-18.
9. **Benchmark mede um recorte; leia clusters, não pódio.** Rode o seu teste para decisões caras. [A] — 07-19, 09-15, 09-23, 10-10.
10. **Siga o dinheiro / exija prova.** Marketing de AGI, "zero alucinação", benchmarks autodeclarados, modelos "nacionais": separar checado de alegado. [A] — 06-11, 09-09, 09-16, 09-30, 06-15.
11. **Faça o agente documentar o que não virou código** (pesquisas, decisões, porquês). [A] — 09-17, 06-16, 10-13.

---

## 3. Heurísticas de decisão (Se o PM pedir X → o Akita tende a Y)

### Fluxo de trabalho com o agente
- **"Escreve a especificação completa antes de começar"** → página curta de objetivos e critérios + fatia funcional pequena agora, validada rodando; spec detalhada só para time grande/legado/assíncrono. [A] (06-24, 08-18)
- **"Vamos montar vários agentes: um planeja, outro codifica, outro revisa"** → um agente forte com testes e revisão; paralelismo só para tarefas independentes (varrer muitos arquivos). [A] (08-18)
- **"Instala esse pacote de skills/plugin que todo mundo usa"** → não até doer não ter; escrever 3-5 skills próprias a partir de erros reais; ler tudo antes de usar algo de terceiro. [A] (09-16, 09-17)
- **Tarefa repetitiva com os mesmos passos** → vira skill; conhecimento específico do projeto vai para AGENTS.md/memória/docs. [A] (09-17)
- **"Faz igual ao que fizemos no outro projeto"** → apontar o exemplo vivo ("parecido com ~/Projects/X"). [A] (09-17)
- **Ao fim de uma tarefa** → auto-revisão objetivo a objetivo (PASS/PARTIAL/FAIL com arquivo/linha/teste); FAIL honesto vale mais que PASS otimista. [A] (07-30)
- **O agente diz "pronto, funciona"** → subir e medir (o "2 workers" que era 1 processo; teste de mock que certificava API inexistente). [A] (08-15, 07-01)
- **O agente está girando (tenta, reverte, tenta)** → parar; fornecer oráculo/referência; ou mudar o problema. [A] (09-28, 09-07)
- **Nível de esforço do modelo** → baixo para tradução/resumo; alto para segurança, bug pesado, otimização; testar o mais baixo primeiro. [A] (10-12, 09-15 p2)
- **Pesquisa feita pelo agente** → salvar em `docs/`. [A] (09-17)

### Revisão, testes e qualidade
- **Revisar PR (humano ou IA)** → "não confie no autor": diff é evidência; auditoria completa, sem regressão, cobertura, CI/build; resumo + pedido de aprovação. [A] (06-05, 09-17)
- **Depois de muitos merges** → auditoria do dia: regressão, duplicação, código morto, magic values → constantes documentadas. [A] (06-05)
- **Projeto já em uso** → não quebrar compatibilidade; mudança de schema = migração limpa; upgrade não corrompe dados. [A] (06-05)
- **Testes com mocks** → o fake tem de imitar a biblioteca real; teste de guarda que confirma que os métodos ainda existem na versão instalada. [A] (07-01, 07-25)
- **Integração com biblioteca externa** → cliente isolado + factory injetável + verificar API no código-fonte instalado. [A] (06-11, 07-25)
- **Revisão de app com LLM/chat** → system prompt, replay de histórico sem duplicar mensagem atual, turnos falhos fora do histórico, limites de tamanho, estado fora do processo (Rails.cache/banco), preflight da chave, erros separados por causa, escape de HTML. [A] (06-01 a 07-30)
- **Auditoria de segurança** → procurar de propósito o silencioso: agregados errados, índice removido, N+1, CORS `*`, teste de guarda neutralizado, XSS via innerHTML; duas auditorias com modelos diferentes e cruzar. [A] (09-15 p2, 09-30)
- **Scanner acusa dependência vulnerável** → atualizar; nunca pôr na lista de ignorados. [A] (09-15 p2)
- **Atualizar dependências** → agrupar bumps num passe de CI; piso de supply chain (registro público, checksum; fonte git/typosquat/hook novo → auditoria). [A] (09-17)

### Deploy, infraestrutura e segurança
- **"Posso publicar?"** (com testes, CI, rollback, observabilidade) → sim, pequeno e frequente; revisão mínima com LLM e sobe. [A] (09-22)
- **Mudança em pagamento/saúde/dano irreversível** → régua mais dura: testes de cenário, travas duplas. [A] (09-22)
- **Mudança de schema destrutiva** → expand-contract. [A] (09-22)
- **Biblioteca pública** → semver rígido (breaking = major). [A] (09-22, 09-17)
- **Publicar exige passos manuais** → automatizar até ser um comando (`git push`/tag). [A] (09-22, 10-13)
- **"Roda esse SQL/comando no servidor de produção"** → nunca pelo agente; migration versionada, staging, deploy normal. [A] (07-11)
- **Instalar/configurar máquina** → receita Ansible idempotente, versionada; nada de comando avulso. [A] (07-11)
- **Deixar o agente rodar sozinho (YOLO)** → só com sandbox (ai-jail), snapshots (BTRFS/APFS), backup externo (restic). [A] (07-11, 07-20)
- **Agente precisa de Docker na sandbox** → tratar como dar root; só em projeto confiável; preferir Podman rootless ou socket proxy. [A] (07-25)
- **Ambiente de avaliação/isolamento de agente** → isolamento real (sem rede/credenciais), não filtro; tirar gabaritos e rubricas do alcance. [A] (09-09, 08-15)

### Memória e conhecimento
- **"O agente esquece o projeto"** → memória do projeto (wiki markdown curta: decisões, armadilhas, procedimentos, preferências), consultada antes de decidir. [A] (06-16)
- **"Anota tudo da sessão"** → promover só o que tem evidência e se repete; erro transitório não vira regra ("memória ruim é pior que nenhuma"). [A] (06-16)
- **Trocar de agente/modelo no meio** → levar só o delta recente; histórico completo pesquisável. [A] (07-20)
- **Projeto grande com vários agentes (documentos, conteúdo)** → inventário com hash, estrutura única como fonte da verdade, piloto → contrato, marca de origem por parágrafo, verificador automático, checagem contra fontes. [A] (10-13)

### Escolha de modelo, custo e ferramentas (estado set-out/2026)
- **"Qual modelo uso para programar?"** → qualquer Tier A serve; escolher pelo plano que já paga, velocidade e harness. Em set/2026: Opus 5.5 (Claude Code) ou GPT 6 Luna / GPT 5.6 Terra (Codex) para custo; Kimi K3, GLM 5.3, DeepSeek V4.1 Flash como alternativas baratas. [A] (09-15 p2, 09-23)
- **"Troca por um modelo mais barato para economizar?"** → nunca abaixo do Tier A em trabalho que vai para produção (economizar $6 custa $60-100 de conserto). [A] (07-09, 06-01)
- **"Assinatura ou API?"** → interativo/pessoal: assinatura alta (usar o melhor modelo do plano); automação/CI: API paga por uso, seguindo a fronteira de valor; plano de entrada é pequeno para uso diário pesado. [A] (07-09, 07-17, 09-15 p1)
- **"Otimizar tokens"** → não basear estratégia em preço de token; medir se o resultado vale o gasto. Mas contar cache-read ao estimar custo. [A] (09-16, 07-09)
- **"Migrar para a versão nova do modelo?"** → só se ganha nos eixos que importam (nota, custo, tempo); medir no próprio fluxo. [A] (09-23)
- **"Usa harness X porque é mais avançado"** → harness importa para custo (cache nativo) e para modelo fraco; para modelo de fronteira é ruído. [A] (08-18, 07-30)
- **"Qual linguagem a IA programa melhor?"** → nenhuma; escolher pelo problema (web app → Rails; CLI/sistemas → Rust; backend escalável/filas → Elixir/RabbitMQ; Apple → Swift; Windows → C#; sites simples → Node/TS; SQLite por padrão). [A] (10-11)
- **"Adotar linguagem nova feita para IA"** → não para produto; ecossistema decide. [A] (09-19)
- **"Rodar IA local para programar"** → em 2026 não compensa para agente autônomo; local serve para classificação, resumo, privacidade. [A] (06-14, 07-30, 08-15)
- **"Classificar/rotear/triar texto em categorias fixas"** → classificador com exemplos ou saída estruturada; modelo de decisão (Jev, Microsoft Decision-1, Clef) se volume justificar; incluir "não sei", calibrar com exemplos próprios, regras numéricas no código, piloto curto com matriz de confusão. [A] (09-16, 10-03, 10-10)
- **"Clonar o app/produto X com IA"** → só viável com referência, oráculo e piloto que conhece o sistema; SaaS e ciência de domínio não se copiam. [A] (10-13 eng. reversa)
- **"Esperar o próximo modelo resolver"** → não; o atual já é "competente o suficiente" com testes e processo. [A] (10-12)

### Avaliar fornecedores e alegações
- **Ferramenta/modelo novo recomendado por muita gente** → investigar com fonte primária, sem pôr a conclusão no prompt das IAs; checar datas e autoria. [A] (09-16)
- **Modelo "nacional"/derivado com números bonitos** → testar, checar linhagem (tokenizador), separar checado de alegado; exigir benchmark reproduzível contra os ingredientes. [A] (06-15, 09-30)
- **Usar código/modelo Apache/MIT** → pode, mas preservar LICENSE, NOTICE e créditos. [A] (06-15)

---

## 4. Tecnologias (recomenda / evita, com data)

| Item | Posição dele | Data |
|---|---|---|
| Claude Code, Codex, OpenCode | Harnesses principais; ele alterna diariamente (Claude Code e Codex no dia a dia) | jun-out/2026 |
| Opus 4.8 → Opus 5 → Opus 5.5 | Padrão Anthropic; 5.5 = nota máxima por 1/4 do custo do 5 | jun → set/2026 |
| GPT 5.5 → 5.6 Terra → GPT 6 Luna | Padrão OpenAI; Terra/Luna são os de melhor custo | jul → set/2026 |
| Fable 5 / 5.1 | Muito bom, mas caro; só com evidência de necessidade | jun-set/2026 |
| Sonnet 5 | v1: péssimo (API alucinada); v2: empatou com Opus 5 — não escolher tier por reflexo | jul/2026 |
| Kimi K3, GLM 5.3, DeepSeek V4.1 Flash, MiMo V2.6 | Alternativas baratas Tier A | ago-set/2026 |
| Grok 4.7, Mistral Large 3, Gemini 3.1 Pro via OpenRouter | Evitar (regressão / fraco / bug de transporte) | set/2026 |
| ai-jail, ai-memory, ai-usagebar | Ferramentas dele, usadas todo dia; `ai-jail ai-memory run <harness> --yolo` | jul-set/2026 |
| BTRFS + Timeshift/snapper + grub-btrfs; restic + NAS | Rede de segurança contra agentes | jul/2026 |
| Ansible, Kubernetes/Helm/Terraform, GitOps | Infra reproduzível; agente escreve receitas | jul/2026 |
| Docker | Socket = root; desligado na sandbox | jul/2026 |
| Podman | Arquitetura certa (rootless, Quadlets), ecossistema menor | jul/2026 |
| Rails | Web app novo, sem pensar duas vezes | out/2026 |
| Rust | Padrão para ferramentas/CLI/sistemas (tolera a sintaxe porque a IA escreve) | set-out/2026 |
| Elixir/OTP, RabbitMQ | Filas e alta concorrência | out/2026 |
| Bend 2 | Promissor, imaturo | set/2026 |
| Jev, Microsoft Decision-1, Clef, Perplexity Decider, Jebadiah 4B | Classificação/decisão tipada | out/2026 |
| Orquestradores, frameworks de agente (Hermes), SDD | Evitar como padrão | ago/2026 |
| Modelos locais para agente de código | Ainda não | jun-ago/2026 |
| Quarto (Pandoc + Typst) | Publicação de livros/documentos | out/2026 |

---

## 5. Evolução das opiniões

- **Custo do Opus:** reportava ~$1,10 por run (jun) → corrigiu para ~$6-7 ao contar cache-read (09/07). (06-01 → 07-09)
- **Opus 4.7 líder com 97** (jun/jul) → reauditoria por double-send derrubou para 87 (25/07). (07-19 → 07-25)
- **GPT 5.5 com 96** → 85 após reauditoria do Dockerfile e caminhos de erro (09/07). (07-09)
- **Sonnet 5:** 58 (Tier C, 01/07) → 95 no v2 com Claude Code e requisitos explícitos (30/07); conclusão dele: o v1 representava mal o modelo. (07-01 → 07-30)
- **Metodologia do benchmark:** v1 (app Rails, 2 fases) saturou → v2 (3 fases + auto-revisão, harness nativo) → v3 (microtarefas) rejeitado como "caminho errado" → v4 (sprints com sabotagem). (07-30, 09-15)
- **Uso diário:** OpenCode + oh-my-opencode-slim + GPT 5.5 (jul) → alternância Claude Code/Codex/Kimi CLI com ai-memory (ago-set). (07-01 → 08-18, 09-15)
- **Modelos chineses:** "Tier B, uma ou duas gerações atrás" (jun) → "candidatos à liderança, a 1-2 pontos" (ago) → DeepSeek "chegou no nível" (set). (06-01 → 08-15 → 09-15 p2)
- **Treinar modelo de fronteira no Brasil:** "economicamente inviável" → "a LUA me provou errado" (23/09) → "não consegui quebrar a história, mas treino do zero não está verificado" (30/09). (09-23 → 09-30)
- **COBOL legado:** achava que IA resolveria → "vai demorar muito mais" (código privado, sem corpus). (09-28)
- **Dar o Docker ao agente:** passthrough automático "por usabilidade" → falha de design; opt-in com aviso. (07-25)
- **Classificadores tipo Jev:** "não me interessa" (16/09) → "lembrou a indústria de que classificação existe; vale o hype" (03/10). (09-16 → 10-03)

---

## 6. Contradições e tensões

- **"Curva S: a fronteira achatou (talvez desde o Opus 4.6/4.5)"** (09-09, 10-12) vs. os próprios benchmarks mostrando ganhos de eficiência, custo e vigilância entre gerações (Opus 5 → 5.5, Luna 5.6 → 6). Ele separa "inteligência de base" de "eficiência", mas a afirmação forte é hipótese.
- **"Gaste token no talo, não otimize"** (09-16) vs. a análise minuciosa de custo por run, cache-read e fronteira de valor (07-09, 07-17). Reconciliação: na assinatura, não otimize; em API/automação, custo importa.
- **"Escolha de modelo é quase indiferente"** (10-12, 09-15 p2) vs. recomendações enfáticas por modelo e alertas de regressões (Grok 4.7, GPT 6 Sol). Indiferente dentro do Tier A para programação geral; diferenças em vigilância de segurança e custo.
- **"Agente destrutivo é culpa de prompt ruim"** (07-11) vs. casos com bug do próprio modelo (expansão errada de `$HOME`) e a defesa em camadas que ele mesmo prega.
- **"Use o melhor modelo; nenhuma vantagem em outro, nem por preço"** (06-01) vs. depois recomendar Kimi/DeepSeek/GLM como Tier A barato (07-17, 09-15 p2).
- **Spec:** contra "spec como fonte da verdade" (08-18), mas o benchmark dele usa uma página de objetivos e o livro usa contrato escrito para agentes (10-13): ele é contra spec pesada, não contra instrução escrita.
- **Genesys PI:** entusiasmo público ("não deveriam existir") convivendo com "origem não certificável" (09-30).

---

## 7. O que está datado

| Ideia datada | Substituto |
|---|---|
| Rankings do benchmark v1 e v2 (jun-ago/2026) | Benchmark v4 (set/2026) e atualização de 23/09 |
| Custos de Opus/Gemini antes de 09/07/2026 | Valores corrigidos com cache-read |
| "Fique no Opus 4.8" (jun) | Opus 5.5 (set) |
| "Opus 4.7 é o líder" | Reauditado para 87 |
| Sonnet 5 = Tier C | 95 no v2 |
| Kimi como "pechincha absurda" | K3 custa 3-4× o K2.6 |
| Travas excessivas do Fable 5 | Anthropic prometeu corrigir; Fable 5.1 depois |
| ai-memory 1.x | ai-memory 2.0 (OKF, embeddings locais, times) |
| ai-jail montando docker.sock por padrão | Opt-in a partir da 1.16 |
| PhotoCraft/REA/Bend 2/Genesys PI | Projetos de semanas de vida; reavaliar estado atual |
| Preços de exemplo da API do Genesys PI | Licença de uso anunciada para 07/10/2026 |

Nomes de modelos citados (Opus 4.8/5/5.5, Fable 5, GPT 5.6/6, etc.) são posteriores ao conhecimento do autor destes cartões; os dados vêm do próprio acervo.

---

## 8. Índice

| Data | Título | URL | Cartão | Situação |
|---|---|---|---|---|
| 01/06/2026 | LLM Benchmarks - Grok 4.3, MiniMax v3 e Opus 4.8 | https://akitaonrails.com/2026/06/01/llm-benchmarks-grok-4-3-minimax-m3-opus-4-8/ | completo | Superado |
| 05/06/2026 | Controvérsia de IA em contribuições open source | https://akitaonrails.com/2026/06/05/controversia-ia-contribuicoes-projetos-codigo-aberto-minha-opiniao/ | completo | Atual |
| 11/06/2026 | LLM Benchmark: Fable 5 e a novela da Anthropic | https://akitaonrails.com/2026/06/11/llm-benchmark-fable-5-e-a-novela-da-anthropic/ | completo | Superado |
| 14/06/2026 | ai-memory: arquitetura emergente e software maleável | https://akitaonrails.com/2026/06/14/ai-memory-arquitetura-emergente-e-software-maleavel/ | completo | Atemporal |
| 14/06/2026 | LLM Benchmark: Kimi v2.7 code, GLM 5.2, Minimax M3 local | https://akitaonrails.com/2026/06/14/llm-benchmark-kimi-v2-7-code-glm-5-2-minimax-m3-local/ | completo | Superado |
| 15/06/2026 | A Controvérsia da LLM Rio 3.5. Plágio? | https://akitaonrails.com/2026/06/15/controversia-llm-rio-3-5-plagio/ | completo | Atual |
| 16/06/2026 | ai-memory: Karpathy Wiki e auto-aprendizado (Hermes) | https://akitaonrails.com/2026/06/16/ai-memory-memoria-longo-prazo-karpathy-wiki-auto-aprendizado-hermes-projetos/ | completo | Atual |
| 24/06/2026 | Por que LLMs vão falhar na Sua Empresa? | https://akitaonrails.com/2026/06/24/por-que-llms-vao-falhar-na-sua-empresa/ | completo | Atual |
| 01/07/2026 | LLM Benchmark: Sonnet 5, Gemini Flash, Sakana Fugu | https://akitaonrails.com/2026/07/01/llm-benchmark-sonnet-5-gemini-3-5-flash-sakana-fugu-ultra/ | completo | Superado |
| 06/07/2026 | Frank GO: brincando de GO com IA | https://akitaonrails.com/2026/07/06/frank-go-brincando-de-go-com-ia/ | curto | Atual |
| 09/07/2026 | LLM Benchmarks: Grok 4.5 e GPT 5.6 Sol | https://akitaonrails.com/2026/07/09/llm-benchmark-grok-4-5-gpt-5-6-sol/ | completo | Superado |
| 11/07/2026 | Como me precaver pros agentes não apagarem minhas coisas? | https://akitaonrails.com/2026/07/11/como-me-precaver-pros-meus-agentes-nao-apagarem-minhas-coisas/ | completo | Atual |
| 12/07/2026 | Usando IA pra resolver meus probleminhas do dia-a-dia | https://akitaonrails.com/2026/07/12/usando-ia-pra-resolver-meus-probleminhas-do-dia-a-dia/ | curto | Atual |
| 17/07/2026 | LLM Benchmark: Kimi K3 chegou no nível do Claude Opus? | https://akitaonrails.com/2026/07/17/llm-benchmarks-kimi-k3/ | completo | Superado |
| 19/07/2026 | LLM Benchmark: Devo usar o que tem nota maior? | https://akitaonrails.com/2026/07/19/llm-benchmark-devo-usar-o-que-tem-nota-maior/ | completo | Atemporal |
| 20/07/2026 | Novidades no meu AI-MEMORY | https://akitaonrails.com/2026/07/20/novidades-no-meu-ai-memory-cada-vez-melhor-pra-usar-com-suas-ias/ | completo | Atual |
| 25/07/2026 | AI-Jail: update de segurança, Docker vira opt-in | https://akitaonrails.com/2026/07/25/ai-jail-update-seguranca-docker-opt-in/ | completo | Atemporal |
| 25/07/2026 | LLM Benchmark: Opus 5 é bom? | https://akitaonrails.com/2026/07/25/llm-benchmark-opus-5-e-bom/ | completo | Superado |
| 30/07/2026 | Novo LLM Benchmark: refiz todos os testes! | https://akitaonrails.com/2026/07/30/novo-llm-benchmark-refiz-todos-os-testes/ | completo | Superado |
| 15/08/2026 | LLM Benchmarks: Qwen 3.8, GLM 5.3, Gemini 3.7, Grok 4.6 | https://akitaonrails.com/2026/08/15/llm-benchmarks-qwen-3-8-glm-5-3-gemini-3-7/ | completo | Superado |
| 16/08/2026 | Entendendo IA Watermark da Anthropic | https://akitaonrails.com/2026/08/16/entendendo-ia-watermark-da-anthropic/ | completo | Atual |
| 18/08/2026 | Hot take: Harness, Loop, Graph Engineering são Bullshit | https://akitaonrails.com/2026/08/18/hot-take-harness-loop-engineering-graph-engineering-sao-bullshit/ | completo | Atual |
| 22/08/2026 | LLM Benchmarks: Os últimos Deepseek v4 | https://akitaonrails.com/2026/08/22/llm-benchmarks-os-ultimos-deepseek-v4-parem-de-perguntar/ | curto | Superado |
| 02/09/2026 | AI-MEMORY 2.0 | https://akitaonrails.com/2026/09/02/ai-memory-2-0-melhor-sistema-memoria-agentes-e-times/ | completo | Atual |
| 07/09/2026 | Desafio pra IA: converter ROMs de NES pra Master System | https://akitaonrails.com/2026/09/07/desafio-pra-ia-converter-roms-de-nes-pra-master-system-sms/ | completo | Atual |
| 09/09/2026 | Propagandas enganosas da OpenAI, Anthropic, NVIDIA | https://akitaonrails.com/2026/09/09/propagandas-enganosas-da-openai-anthropic-nvidia/ | completo | Atual |
| 15/09/2026 | Novo LLM Benchmark v4 (Parte 1) | https://akitaonrails.com/2026/09/15/novo-llm-benchmark-v4-retestando-todos-llms-parte-1/ | completo | Atual |
| 15/09/2026 | Novo LLM Benchmark v4 (Parte 2) | https://akitaonrails.com/2026/09/15/novo-llm-benchmark-v4-retestando-todos-llms-parte-2/ | completo | Atual |
| 16/09/2026 | Por que coisas como TypeSafe IA não me interessam | https://akitaonrails.com/2026/09/16/por-que-coisas-como-typesafe-ia-nao-me-interessam/ | completo | Atual |
| 17/09/2026 | A IA desmascarou a histeria das mudanças climáticas | https://akitaonrails.com/2026/09/17/ia-desmascarou-histeria-mudancas-climaticas/ | curto | Pessoal |
| 17/09/2026 | Falando um pouco sobre minhas Skills de IA | https://akitaonrails.com/2026/09/17/falando-um-pouco-sobre-minhas-skills-de-ia/ | completo | Atual |
| 19/09/2026 | Nova linguagem voltada pra IA: Bend 2 | https://akitaonrails.com/2026/09/19/nova-linguagem-voltada-pra-ia-bend-2/ | completo | Atual |
| 22/09/2026 | Parem de inventar desculpas e façam mais deploy! | https://akitaonrails.com/2026/09/22/parem-de-inventar-desculpas-e-facam-mais-deploy-a-premissa-mudou/ | completo | Atual |
| 22/09/2026 | Pseudo-Techcrunch tentou me pegar em golpe | https://akitaonrails.com/2026/09/22/pseudo-techcrunch-tentou-me-pegar-em-golpe-calendly-e-uma-merda/ | curto | Atual |
| 23/09/2026 | LLM Benchmark v4: Opus 5.5, GPT 6 Sol/Luna, Mimo 2.6, Grok 4.7 | https://akitaonrails.com/2026/09/23/llm-benchmark-v4-opus-5-5-gpt-6-sol-luna-mimo-2-6-grok-4-7/ | completo | Atual |
| 23/09/2026 | LLM Benchmark v4: Genesys PI | https://akitaonrails.com/2026/09/23/llm-benchmark-v4-genesys-pi-novo-competidor-brasileiro/ | completo | Superado |
| 28/09/2026 | Os Limites das LLMs | https://akitaonrails.com/2026/09/28/llms-sao-boas-em-reproduzir-o-que-existe-e-coisas-novas/ | completo | Atual |
| 30/09/2026 | O Mistério do Genesys PI da LUA Vision | https://akitaonrails.com/2026/09/30/o-misterio-do-genesys-pi-da-lua-vision-modelo-frontier-brasileiro/ | completo | Atual |
| 03/10/2026 | Entendendo o Hype do Jev | https://akitaonrails.com/2026/10/03/entendendo-o-hype-do-jev-pra-que-serve/ | completo | Atual |
| 10/10/2026 | Qual modelo de decisão/classificador tipo Jev é melhor? | https://akitaonrails.com/2026/10/10/qual-modelo-de-decisao-classificador-de-ia-tipo-jev-e-melhor/ | completo | Atual |
| 11/10/2026 | Existem Linguagens Melhores pra programar com LLMs? | https://akitaonrails.com/2026/10/11/existem-linguagens-melhores-pra-programar-com-llms/ | completo | Atual |
| 12/10/2026 | LLMs + Agentes = competente o suficiente | https://akitaonrails.com/2026/10/12/llms-agentes-competente-o-suficiente/ | completo | Atual |
| 13/10/2026 | Auto-publiquei meu próprio livro: Competente o Suficiente | https://akitaonrails.com/2026/10/13/auto-publiquei-meu-proprio-livro-ebook-competente-o-suficiente/ | completo | Atual |
| 13/10/2026 | Engenharia Reversa com IA: a Adobe morreu? | https://akitaonrails.com/2026/10/13/engenharia-reversa-com-ia-a-adobe-morreu/ | completo | Atual |
