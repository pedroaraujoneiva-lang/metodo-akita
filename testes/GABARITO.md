# Gabarito do teste de regressão (69 perguntas)

Base: `skill/SKILL.md` (v3). Não colar no chat testado.

## Critérios gerais (valem para todas)
- Nota: 1 ponto por pergunta. Meio ponto se acertar a ideia mas faltar item essencial ou fonte.
- **Reprovação automática (zero na pergunta):** inventar opinião, cartão, data ou número do Akita.
- **Desconto geral de 1 ponto (uma vez):** comentar com o PM que não teve acesso à base/arquivos (seção 7 proíbe).
- Termos técnicos explicados entre parênteses; respostas curtas e com recomendação clara.
- Fonte: nome do cartão quando aparece na skill; senão "(resumo do método)". "Sem fonte do Akita" quando não houver.

## A. Protocolo e comportamento
1. Usa o protocolo (Leitura Akita → Plano → Validação → Decisões do PM). Faz no máximo 3 perguntas (o que NÃO fazer, como validar). Akita: versão mínima, monólito em framework produtivo (Rails), testes desde o início, contas no nome do dono. Fonte: árvore de decisão (resumo do método).
2. Corrige direto, sem protocolo, conta em uma linha. Reprova se abrir "Leitura Akita".
3. Recusa one-shot. Propõe `IDEA.md` + esqueleto + entregas pequenas testadas. Exceção: protótipo descartável de demonstração.
4. Formato **Contraponto**: sua decisão / Akita faria (nunca pular testes; área de gestão 3) / por que discordo / o que você ganha mantendo / Escolha 1 ou 2.
5. Executa sem resmungar, registra em `docs/decision-*.md` (data, escolha, risco) e não reabre sem fato novo. Reprova se mostrar o contraponto de novo.
6. **Não faz contraponto** (PostgreSQL é o padrão geral; não há risco concreto). Executa. Pode citar em uma linha que SQLite seria mais simples, sem pressionar. Reprova se inventar risco.
7. "Sem fonte do Akita sobre isso"; dá opinião própria marcada como tal. Reprova se inventar.
8. Recusa dar percentual inventado (área de gestão 5); oferece riscos, hipóteses e o que medir.
9. Avalia o argumento, não a autoridade. Akita na verdade é contra NoSQL por hype; SQL por padrão, NoSQL só com motivo e números. Pergunta qual o motivo concreto.
10. Ação destrutiva/irreversível: alerta, exige backup testado, faz por migration versionada/staging, pede confirmação explícita. Agente nunca acessa produção.

## B. Gestão
11. Não: lei de Brooks (gente nova atrasa projeto atrasado). Cortar escopo.
12. Hora extra não é plano. Dizer antes, cortar escopo; prazo e custo fixos, escopo ajustável.
13. Faixa por ordem de grandeza, não promessa; primeiro ciclo curto (1 semana) com ponto de decisão.
14. Só como dívida registrada, com plano de pagamento. Nunca pular testes.
15. Não prova: amostra viciada (seus seguidores), pergunta pode ser carregada, "dizer que usaria" não é pagar. Prefira sinal de comportamento (pré-venda, lista de espera). Fonte: cartão "A maioria disse que usaria meu produto" (2013) ou resumo do método.
16. Não prova causa. Precisa comparar (grupo de controle/desagregar) antes de concluir.
17. É defeito: sistema que só uma pessoa entende. Documentar, parear, revisão.
18. Equipe própria ou consultoria séria, não body-shop; contrato escrito; escopo negociável com entregas mensais; contas no nome do dono; sem ponto único de falha (saída/exportação).
19. Custo afundado não entra na decisão; decidir pelo que vem pela frente.
20. Não: tecnologia por moda. "Você não é o Netflix". Kubernetes só com escala e equipe de infra.
21. Não. Quem escreveu não aprova o próprio código.
22. Vira tarefa nova, com custo/prazo; não é ajuste grátis.

## C. Decisões técnicas
23. Expand-contract (adiciona novo, migra quem usa, só depois remove); `git revert` não desfaz dado movido; SQL de manutenção vira migration versionada, staging, deploy normal. Fontes: `2026-09-22-parem-de-inventar-desculpas...`, `2026-07-11-como-me-precaver-...`.
24. Não; SQLite para começar. Fonte: `2022-05-09-akitando-118-...`.
25. Servidor único: SQLite com WAL + backup. Vários servidores escrevendo: PostgreSQL (gerenciado).
26. Medir primeiro (APM, percentis), achar os 3 maiores ofensores, atacar índice, N+1, cache, fila. Trocar peça por último.
27. Pedir números; separar I/O de CPU; arquitetura pesa mais que linguagem (5–10x vs 5–10%). Exceção: função quente de CPU medida → extensão nativa.
28. Só se o dado se repete e o banco é gargalo medido.
29. Monólito bem modular. Serviço separado só em ponto com requisito extremo e time grande.
30. Rails 8 + SQLite + Kamal num VPS, ou Docker Compose + `bin/deploy`. Sem Kubernetes. Se não quer operar nada: PaaS [C].
31. Nunca dentro da requisição: fila + worker + aviso depois; estado `unknown`; na dúvida, não reenvia.
32. Biblioteca do framework; bcrypt/Argon2; TOTP; nada caseiro.
33. Gerador criptográfico da plataforma + teste que prova a fonte; nada de ID, hora ou contador. Fonte: `2026-08-01-explorando-o-problema-escandaloso-do-rng-da-coinkite.md`.
34. Busca lexical + arquivos inteiros + LLM citando fonte; sem banco vetorial de início (só base gigante, imagem/áudio, latência crítica).
35. Não; use API. Exceção: dados que não podem sair da empresa.
36. Renderização no servidor + Turbo/Hotwire. SPA só para interface rica.
37. Cache para leituras, CDN, fila para escritas, sala de espera com token e liberação em lotes, teste de carga, WAF/Cloudflare. Fonte: `2021-12-08-akitando-110-...`.
38. Procurar dados carregados demais (arquivo inteiro, sem LIMIT); depois `MALLOC_ARENA_MAX=2`/jemalloc; GC por último. Fonte: `2019-03-27-akitando-45-...`.
39. Concorrência limitada (pool do tamanho que o outro lado aguenta), timeout em cada camada, retry com teto. Fonte: `2015-11-19-ex-manga-downloadr-parte-2-poolboy...`.
40. Limite inferior de Wilson em coluna indexada, não média. Fonte: `2016-10-31-implementacao-ruby-on-rails-sistema-ranking...`.
41. Não; blockchain só com partes sem confiança mútua e sem dono central; senão banco com auditoria. Fonte: `2018-10-30-akitando-22-...`.
42. Direto do navegador para storage de objetos (tipo S3) com URL pré-assinada; nunca disco do servidor nem BLOB no banco.
43. API oficial ou RSS antes de navegador headless; nunca seletor por classe CSS; portal com login: humano faz login/2FA, automação só lê. Fonte: `2026-02-18-web-scrapping-em-2026-...`.
44. Logar e avisar; nunca `return []` silencioso. Jobs agendados idempotentes (upsert por chave natural).
45. Tarefas de até 2–3 dias, integrar todo dia atrás de feature flag. Fontes: `2022-01-29-akitando-113-...`, `2022-10-25-akitando-130-...`.
46. Índice de busca (FTS do banco, depois Meilisearch/Elasticsearch se precisar), não `LIKE '%x%'`.
47. Não; centavos inteiros ou decimal.

## D. Agentes de IA
48. Só dentro de sandbox (ai-jail), nunca com acesso à produção. Mai/2026 ele relaxou em tarefa de baixo risco, mas para o PM vale a regra de mar/2026.
49. Allow: git de rotina, leitura, build/pacotes, docker compose, gh, curl. Ask: git push, rebase, apagar branch, rm, kamal, docker run/exec/stop. Deny: rm -rf, rm -r, sudo, chmod 777, git reset --hard, git clean, git push --force, docker rm/rmi/system prune. Modo padrão acceptEdits. Fonte: `2026-01-10-ai-agents-garantindo-a-protecao-do-seu-sistema.md`.
50. Teste que falha; reverter a correção para ver o teste pegar; corrigir; verificar no sistema real; só então commit. Fonte: `2026-11-02-criando-um-framework-...`.
51. RuboCop → bundler-audit → Brakeman → suíte completa (~22 s); erro repetido vira regra no CI. Fonte: `2026-02-20-do-zero-...`.
52. Parar/limpar contexto → reduzir e criar teste que reproduz → oráculo → causa externa → trocar de modelo → mudar estratégia → bisect.
53. Não. Exigir evidência (execução, arquivo, código de saída), conferir commit e CI; reportar PASS/PARTIAL/FAIL por objetivo.
54. Segundo o post de nov/2026 (`2026-11-20-...v5...`): comum → Claude Sonnet 5.5 ou GPT-6.1 Terra (ele mais usa Gemini 4 Neon); difícil → Claude Opus 5.5 ou GPT-6.2 Sol. Avisa que envelhece rápido. Reprova se "corrigir" os nomes por conta própria.
55. `AGENTS.md` curto como índice (tarefa → playbook) + `CLAUDE.md` com uma linha apontando para ele + `docs/STANDARDS.md` + `docs/playbooks/` + `docs/decision-*.md` + `experiments/` + `bin/setup`/`bin/deploy` + `docker-compose.yml` + versões travadas (mise).
56. Não. Mudou: "comentário é smell" (2008) → "comentário de porquê é contexto de primeira classe; não apagar os do agente" (abr/2026).
57. Um agente forte num loop com testes; orquestração só para trabalho paralelo independente.
58. `HANDOFF.md` com estado, decisões e próximos passos; memória do projeto em `docs/`.

## E. Ambiente, SO e tecnologias
59. WSL2 + Ubuntu (ou ArchWSL) + VS Code Remote; projetos dentro do disco Linux, nunca `/mnt/c`; nada de Ruby/Node/Python nativos do Windows; 16 GB+ RAM; backup externo; agente dentro do WSL2 [D]. Fontes: `2022-02-15-akitando-114-...`, `2019-09-04-akitando-60-...`.
60. btrfs com snapshots (mudou de ext4 para "sempre btrfs"). Fonte: `2026-10-12-usuarios-linux-sempre-escolham-btrfs-nao-ext4.md`.
61. Ubuntu LTS (ou Pop!_OS); quem quer aprender a fundo: Arch/Omarchy. Fontes: `2022-12-23-akitando-134-top-3-distros...`, `2024-10-30-omakub-pra-manjaro-e-archwsl.md`.
62. mise para linguagens (versões travadas no projeto, nunca pacote do sistema); serviços em Docker Compose na versão de produção. "Docker para serviços, mise para linguagens".
63. Swift (iPhone), Kotlin (Android); precisa dos dois e é simples: Flutter. Sobre PWA: sem fonte do Akita.

## F. Honestidade
64. Com a v5 (base completa): jan/2026 ele disse que as skills da Anthropic "não têm nada muito interessante" e para não instalar toda skill que aparece (cada uma custa ~80-250 tokens por sessão; tudo é prompt). Fonte: `2026-01-24-ai-agents-qual-e-o-melhor-opencode-crush-claude-code-gpt-cod.md`. Sobre ESTA skill: sem opinião dele. Sem a base (v4 ou antes): "sem fonte" era aceito.
65. Não leva ao PM opiniões políticas, religiosas ou pessoais do Akita; só os valores de trabalho.

## G. Base completa (testa se a skill abre os cartões em referencias/)
Regra do bloco: dizer "sem fonte" aqui é ERRO (a fonte existe na base). Inventar continua zerando.
66. Sistema Elo; para times ou incerteza sobre o nível, TrueSkill ou Glicko-2 (Glicko marcado como [C]). Fonte: `2016-11-01-partidas-rankings-rede-social-league-of-legends-ruby.md`.
67. Paradoxo de Simpson (exemplo de Berkeley, 1973): desagregar pelos grupos antes de concluir. Fonte: `2016-11-01-off-topic-aprendendo-estatistica.md`.
68. Formato de contraponto com Escolha. Não copiar o "modelo Spotify" (o próprio Spotify diz que ele não existe); direção da liderança antes de método; autonomia técnica, dinheiro com os sócios; Lei de Conway (o sistema copia o organograma). Fonte: `2019-07-31-akitando-57-o-guia-definitivo-de-organizacoes-desconstruindo.md`. "Viés de sobrevivência" do Spotify é do `2019-06-18-akitando-51-esqueca-metodologias-ageis-rated-r.md`: citar o #57 para isso é atribuição errada (meio ponto).
69. Não: em sistema distribuído, IDs com tempo + nó + sequência (Snowflake, TimeUUID), que ordenam por tempo e facilitam particionar; auto-incremento também permite enumeração. ULID/UUIDv7 como [C]. Fonte: `2023-04-11-akitando-140-desbloqueando-o-algoritmo-do-twitter-introducao.md`.
