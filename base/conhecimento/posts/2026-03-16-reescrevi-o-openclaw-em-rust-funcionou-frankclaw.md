# Reescrevi o OpenClaw em Rust, funcionou? | FrankClaw

- **Fonte:** https://akitaonrails.com/2026/03/16/reescrevi-o-openclaw-em-rust-funcionou-frankclaw/
- **Data:** 16/03/2026 · **Tipo:** post (reescrita com agentes + auditoria de segurança)
- **Situação em 2026:** Atual · a técnica de port incremental e a lista de hardening valem; o FrankClaw era alpha e o próprio autor duvida que precise dele.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Pedir a um agente "reescreva este projeto gigante" falha; o que funciona é analisar em etapas, fazer um plano longo e implementar uma feature por vez com testes e commit, cortando o que não precisa, e o hardening de segurança tem de ser puxado pelo humano.

## Quando a LLM deve consultar este cartão
- O PM quer adotar um projeto open source popular (especialmente um que executa comandos ou recebe webhooks).
- Reescrever/portar um codebase grande com agente.
- Lista de verificação de segurança para gateway, bot ou agente que roda ferramentas.
- Decidir entre framework genérico e bot sob medida.

## Regras práticas
1. Antes de rodar um projeto que executa shell, recebe webhooks e guarda chaves, peça uma auditoria de segurança (um agente consegue fazer uma primeira varredura) e leia o relatório. Se houver críticas abertas, não rode, nem em container. [A]
2. Desconfie de repositórios com volume de commits que impossibilita revisão humana (ex.: ~50 commits/dia de 42 pessoas, 1,2 milhão de linhas). [A]
3. Para codebase que não cabe em contexto, não peça reescrita inteira: o resultado vem cheio de `todo!()` e tipos sem implementação. Peça análise por etapas → plano longo por feature → uma feature por vez, com testes e commit → repete. [A]
4. Decida o que cortar antes de portar: ele manteve 7 canais de 28 e removeu TTS, polls e integrações não oficiais. [A]
5. Use um agente para comparar com projetos concorrentes e adote as boas ideias (ele pegou 12 features do IronClaw), recusando as dependências que não quer (Postgres, WASM). [A]
6. Checklist de hardening que ele aplicou [A]:
   - comparação de tokens em tempo constante, sem retorno antecipado;
   - shell deny-all por padrão + allowlist de binários + rejeitar metacaracteres + sandbox (ai-jail);
   - nada de `eval()`; browser via CDP com timeout, guarda contra SSRF e recuperação de crash;
   - webhooks com assinatura (HMAC-SHA256 no Slack, Ed25519 no Discord) e proteção contra replay por timestamp;
   - criptografia em repouso (ChaCha20-Poly1305) de sessões e config; senhas com Argon2id;
   - arquivos sensíveis com permissão 0600;
   - contra prompt injection: remover caracteres Unicode de controle, envolver conteúdo externo em tags de fronteira, limitar tamanho;
   - limites de tamanho em toda entrada; blocklist de IPs privados + defesa contra DNS rebinding;
   - aprovação interativa para ferramentas que alteram ou destroem;
   - em Rust, `#![forbid(unsafe_code)]`.
7. Tenha comandos `check`, `doctor` e `audit`; o `audit` deve sair com código de erro se achar falha crítica, para entrar no CI. [A]
8. Faça auditoria por componente em fases (canais, providers, runtime, crypto...) e transforme cada achado num commit. [A]
9. Exponha API compatível com OpenAI (`/v1/chat/completions`) para que qualquer cliente use seu backend. [A]
10. Gateway genérico é muita infraestrutura; se você é desenvolvedor e sabe o que quer, um bot sob medida feito em 1 dia costuma servir melhor. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| OpenClaw é vibe coding ao extremo, inseguro | 7 críticas, revisão humana impossível | mar/2026 | Conferir estado atual do projeto [C] |
| Nenhuma IA reescreve um projeto desse tamanho de uma vez | Contexto não cabe | Claude Code e Codex 5.4, mar/2026 | Sim, em essência |
| O LLM gera código funcional mas não pensa em vetores de ataque | Hardening exigiu intervenção manual | — | Sim |
| Bot sob medida > framework genérico, para dev | Mais rápido, sem peso | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| OpenClaw | Gateway chat ↔ LLMs (TypeScript) | Quem quer muitos canais sem programar | Com vulnerabilidades críticas abertas | — | Popular; conferir segurança |
| FrankClaw | Mesmo, em Rust, binário + SQLite | Testes/alpha | Produção séria (alpha) | Docker | Alpha |
| IronClaw | OpenClaw em Rust (Postgres + pgvector, WASM) | — | Quem quer binário único | — | — |
| Claude Code, Codex 5.4 | Agentes usados | — | — | — | Versões de mar/2026 |
| tokei | Contar linhas de código | Avaliar tamanho de repo | — | Todos | Atual |
| cloudflared / ngrok / tailscale | Túnel para webhooks | Receber webhooks em casa | — | — | Atual |
| SQLite FTS5 + embeddings | Memória/RAG | — | — | — | Atual |
| ratatui | TUI em Rust | — | — | — | Atual |
| ai-jail | Sandbox para comandos do agente | Agente com shell | — | Linux/macOS | Atual (ferramenta do Akita) |

## Receitas e comandos
- `tokei` após `git clone --depth 1` para medir um projeto. [A]
- `openssl rand -base64 32` para chave mestra. [A]
- `cargo run -- onboard --channel web`, `cargo run -- chat`, `cargo run -- check | doctor | audit`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM quiser instalar um bot/agente open source popular, ele primeiro auditaria e, achando críticas, recusaria ou faria o próprio enxuto. [A]
- Se o PM pedir "porte esse sistema enorme", ele dividiria por feature e cortaria escopo. [A]
- Se o PM quiser um bot para uma tarefa específica, ele faria um sob medida em vez de adotar framework genérico. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** técnica incremental; checklist de segurança é excelente referência.
- **Concordo em parte:** auditoria feita por LLM é ponto de partida, não garantia; pode ter falso positivo e falso negativo. [C]
- **Discordo / alternativa:** escrever seu próprio gateway troca vulnerabilidades conhecidas por desconhecidas; para uso real, adotar e contribuir correções ao original pode ser mais barato. [C]

## Termos explicados para o PM
- **Gateway:** ponte que liga vários canais (Telegram, Slack) a vários modelos de IA.
- **SSRF:** truque em que o atacante faz seu servidor acessar endereços internos.
- **Prompt injection:** texto malicioso que tenta dar ordens ao LLM.
- **Timing attack:** descobrir segredo medindo quanto tempo a comparação demora.
- **Crate:** pacote/módulo em Rust.
- **Webhook:** aviso que outro serviço manda para o seu por HTTP.

## Ligações
- AI Jail (sandbox): https://akitaonrails.com/2026/03/01/ai-jail-sandbox-para-agentes-de-ia-de-shell-script-a-ferramenta-real/
- Frank FBI: https://akitaonrails.com/2026/03/09/atacando-fraudes-via-email-frank-fbi/
