# Do Zero à Pós-Produção em 1 Semana - Como usar IA em Projetos de Verdade | Bastidores do The M.Akita Chronicles

- **Fonte:** https://akitaonrails.com/2026/02/20/do-zero-a-pos-producao-em-1-semana-como-usar-ia-em-projetos-de-verdade-bastidores-do-the-m-akita-chronicles/
- **Data:** 20/02/2026 · **Tipo:** post (relato de projeto, parte 9 e final da série The M.Akita Chronicles)
- **Situação em 2026:** Atual · é o relato mais completo do método de trabalho do Akita com agentes de código, e os posts seguintes (mar–mai/2026) só o reforçam.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
IA programando sozinha é receita para desastre; o que funciona é Extreme Programming (XP) com o agente como par: humano decide o quê e o porquê, agente faz o como, com TDD, CI em todo commit, small releases e refatoração contínua.

## Quando a LLM deve consultar este cartão
- Começar qualquer projeto novo com o PM usando um agente de código (Claude Code, Codex, OpenCode etc.).
- Decidir quanto teste escrever, quando refatorar, como montar o CI.
- O PM pede "faz o sistema inteiro a partir desta spec" (one-shot).
- Montar ou atualizar o `CLAUDE.md` / `AGENTS.md` do projeto.
- Decidir arquitetura de pipelines com mais de uma linguagem (ex.: Rails + Python).
- Problemas de entrega de email (Gmail jogando no spam).

## Regras práticas
1. Quando o PM quiser o sistema "de uma vez a partir de uma spec", explique que one-shot gera protótipo sem testes, segurança, erros tratados nem deploy; trabalhe em iterações curtas, porque o sistema certo surge da iteração, não da especificação. [A]
2. Trate o agente como par de pair programming, não como gerador de código: o humano navega (direção, contexto, questionamento), o agente pilota (escreve, roda testes, propõe). Quando o humano dita código exato, o resultado piora. [A]
3. Quando a LLM propuser algo com muitos estados, filas e camadas, simplifique antes de codar. Exemplo dele: máquina de estados de 8 estados virou 4 (pending, sending, sent, unknown) com regra "na dúvida, não reenvia". [A]
4. Cada commit em master tem que passar no CI e estar pronto para produção; nada de "commit quebrado que eu conserto no próximo". [A]
5. CI mínimo num projeto Rails: RuboCop (estilo) → bundler-audit (gems vulneráveis) → Brakeman (análise estática de segurança) → suíte completa de testes. Rápido (~22 s). [A]
6. Escreva testes junto com o código (TDD), não depois. Meta saudável: mais linhas de teste do que de código (ele teve 1,5x) e cobertura de 80%+ de linhas; integrações externas ficam mockadas. Sem testes, o agente entrega código plausível que quebra em silêncio o que funcionava. [A]
7. Refatore continuamente, em passos pequenos ("extrai isso num concern/serviço"). O agente sozinho não refatora: empilha código novo sobre o velho. O humano decide o que extrair e como fica a interface. [A]
8. Segurança é hábito, não fase: rode análise estática em todo commit e corrija no mesmo commit. O agente implementa o que se pede, mas raramente sugere SSRF, rate limiting, criptografia em repouso sem que se peça. [A] → a LLM deve propor essas proteções ativamente ao PM. [D]
9. Mantenha um `CLAUDE.md` vivo (o dele tem ~700 linhas): arquitetura, stack, variáveis de ambiente, estrutura de pastas, serviços/jobs/models, "common hurdles" com soluções, padrões de design, pipeline, checklist pós-implementação. Toda descoberta vira entrada nele, para a próxima sessão já saber. [A]
10. Quando o LLM inventa dados (ex.: números de mercado), troque por fonte real (API) e deixe o LLM só comentar. [A]
11. Prefira APIs oficiais e estáveis a scraping frágil (trocou DuckDuckGo por Brave Search API). Quando o site bloqueia clientes HTTP (TLS fingerprinting), use navegador headless real. [A]
12. Em sistemas com duas linguagens, deixe cada uma no que faz melhor e integre pelo mais simples: Rails orquestra, Python serve TTS por HTTP, conteúdo via sistema de arquivos. [A]
13. Prompts de personalidade precisam ser explícitos ("nunca diz 'talvez'"), porque o LLM suaviza opiniões. Cada ajuste de prompt é um commit testado com dados reais. [A]
14. Emails em massa para Gmail exigem headers `List-Unsubscribe` e `List-Unsubscribe-Post` (RFC 8058) desde fev/2024; sem isso o domínio inteiro é penalizado. [A]
15. O agente nunca diz "não"; quem freia over-engineering e insegurança é o humano. [A] → Para a LLM do PM: diga "não" ou "isso é perda de tempo" quando for o caso, já que o PM ainda não consegue fazer esse papel sozinho. [D]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| One-shot prompt é mito | Só 37% dos 274 commits foram features; o resto é bug, segurança, deploy, testes, docs | fev/2026 | Sim |
| TDD é mais importante com IA, não menos | CI pegou bug real 50+ vezes em 274 commits | fev/2026 | Sim |
| XP é o processo natural com agente | Mesmo dev + mesmo agente: projeto com XP teve 3x mais commits/dia que o sem disciplina (FrankMD) | fev/2026 | Sim |
| IA é multiplicador, não substituto | Dev medíocre faz código medíocre mais rápido | fev/2026 | Sim |
| O ganho real é eliminar tempo morto | ~70% do tempo seria boilerplate, docs de API, testes mecânicos | fev/2026 | Sim |
| Agente é ruim em arquitetura, domínio, opinião, segurança proativa e priorização | Observado no projeto | fev/2026 | Em grande parte; modelos melhoraram, mas o freio humano segue necessário [D] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Code | Agente de código no terminal, par de programação | Projetos reais com o método XP | Sozinho, sem testes/CI | Linux/macOS (terminal) | Atual (preferido dele em abr/2026) |
| Ruby on Rails 8 + Minitest | Apps web, jobs | Apps solo/pequenos | — | Linux | Atual |
| RuboCop, bundler-audit, Brakeman | Estilo, gems vulneráveis, segurança estática | Em todo commit no CI | — | Qualquer | Atual |
| SimpleCov | Cobertura de testes | Medir linha e branch | Não persiga 100% | Ruby | Atual |
| Kamal | Deploy de containers | Deploy simples em VPS | — | Linux servidor | Atual |
| Amazon SES | Envio de email | Newsletter | — | Nuvem | Atual |
| RubyLLM | Integrar LLMs em Ruby (tools) | Apps Rails com IA | — | Ruby | Atual |
| OpenRouter | Acesso a vários modelos via uma API | Gerar conteúdo | — | Nuvem | Atual |
| Hugo + Hextra, Netlify | Blog estático | Sites de conteúdo | — | — | Atual |
| Chromium headless (stealth) | Scraping de sites que bloqueiam HTTP comum | Yahoo Finance, SPAs | Quando houver API oficial | Linux | Atual |
| Brave Search API | Busca web por API (2.000 queries/mês grátis em fev/2026) | Ferramenta de busca do bot | — | Nuvem | Conferir limites atuais |
| Qwen TTS (Python), RunPod | Gerar voz do podcast em GPU | Podcast | — | GPU na nuvem | Atual |
| Stimulus | JS no Rails | Apps Rails | Arquivo único gigante | Navegador | Atual |

## Receitas e comandos
- Ordem do CI: `rubocop` → `bundler-audit` → `brakeman` → testes (em paralelo). [A]
- Deploy: `kamal deploy` (~2 minutos). [A]
- Fluxo de uma feature (exemplo List-Unsubscribe): pergunta do problema → investigação humano + agente → agente implementa com testes, humano valida → CI (Brakeman avisou do `skip_forgery_protection`, revisado como condicional) → deploy. ~25 minutos no total. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "faz tudo desta spec de uma vez", ele recusaria o one-shot e quebraria em pequenas entregas testadas, cada uma em produção. [A]
- Se a primeira proposta do agente tiver 8 estados e filas de retry, ele cortaria para o mínimo que resolve. [A]
- Se um arquivo passar de algumas centenas de linhas, ele extrairia módulos já, antes de virar cirurgia de emergência (o `app_controller.js` do FrankMD chegou a 4.990 linhas). [A/D]
- Se o PM perguntar "precisa de teste num projeto pessoal?", sim: o projeto sem testes foi 3x mais lento. [A]
- Se o PM perguntar quanto tempo um sistema leva com IA, ele lembraria que o ganho dele vem de 30 anos de experiência; não é garantido para quem não sabe revisar. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** XP + CI + testes como rede de segurança do agente é a prática mais sólida; é o que ferramentas e times maduros adotaram em 2026. [C]
- **Concordo em parte:** a estimativa "200 user stories = 30 semanas de Scrum" é conta de guardanapo; serve como ilustração, não como métrica. O próprio Akita ressalva que o projeto é solo, sem revisão externa. [D]
- **Discordo / alternativa:** para o PM, que não sabe revisar código, o papel de "adulto na sala" não pode ser só humano; a LLM precisa assumir parte dele (propor segurança, dizer não, simplificar) e mostrar provas (testes, CI verde) em vez de pedir confiança. [C]

## Termos explicados para o PM
- **Extreme Programming (XP):** conjunto de práticas ágeis dos anos 1990/2000: programação em par, testes primeiro, entregas pequenas, integração contínua, refatoração constante.
- **TDD:** escrever o teste que descreve o comportamento antes ou junto do código.
- **CI (integração contínua):** robô que roda verificações automáticas a cada commit.
- **Small releases:** entregar em pedaços pequenos e funcionais, não num "big bang".
- **Refatorar:** reorganizar o código sem mudar o que ele faz.
- **Brakeman:** scanner que procura falhas de segurança em código Rails.
- **SSRF:** ataque em que o servidor é induzido a acessar endereços internos.
- **CLAUDE.md:** arquivo de instruções que o agente lê em toda sessão; o "manual de integração" do projeto.

## Ligações
- Software Nunca Está 'Pronto' (01/03/2026): https://akitaonrails.com/2026/03/01/software-nunca-esta-pronto-4-projetos-a-vida-pos-deploy-e-por-que-one-shot-prompt-e-mito/
- RANT: o Akita abriu as pernas pra IA?? (24/02/2026): https://akitaonrails.com/2026/02/24/rant-o-akita-abriu-as-pernas-pra-ia/
- 37 dias de Imersão em Vibe Coding (05/03/2026): https://akitaonrails.com/2026/03/05/37-dias-de-imersao-em-vibe-coding-conclusao-quanto-a-modelos-de-negocio/
