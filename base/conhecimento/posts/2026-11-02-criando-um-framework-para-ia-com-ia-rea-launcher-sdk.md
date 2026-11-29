# Criando um framework para IA com IA: REA Launcher SDK

- **Fonte:** https://akitaonrails.com/2026/11/02/criando-um-framework-para-ia-com-ia-rea-launcher-sdk/ · repositório https://github.com/akitaonrails/rea-launcher-sdk
- **Data:** 02/11/2026 · **Tipo:** ensaio + relato de engenharia com agentes
- **Situação em 2026:** Atual · é o relato mais detalhado do lote sobre **como o Akita estrutura projetos para agentes** (AGENTS.md, playbooks, padrões, testes, CI, checkpoints de decisão humana).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Framework se extrai de vários projetos reais e nunca se desenha antes; com agentes, ele fez sete launchers de jogos, deixou divergirem, mandou o Claude normalizar e extrair o rea-launcher-sdk (0.1 → 0.3.3 em ~4 h), embutiu suas regras de engenharia (teste antes da correção, snapshots dourados, testes headless, CI, verificação no sistema real) em AGENTS.md + playbooks, e os launchers novos caíram de 70–90 commits/8–18 h para <20 commits/~4 h com >85% de cobertura.

## Quando a LLM deve consultar este cartão
- Organizar um repositório para ser trabalhado por agentes (AGENTS.md, playbooks, padrões, skills).
- O PM quer "criar uma biblioteca/framework/plataforma" antes de ter os produtos.
- Corrigir bugs com agente (teste primeiro, verificação real, commit só com confirmação).
- Definir pontos em que o agente para e pede decisão ao PM.
- Combater "AI slop": como garantir qualidade de código gerado.

## Regras práticas
1. Não comece pelo framework. Faça o mesmo tipo de projeto várias vezes, compare, normalize com refatoração e só então extraia o comum. "Você só sabe o que é comum depois de ver a mesma coisa feita três, quatro, cinco vezes." (O Rails saiu do Basecamp.) [A]
2. Ao copiar um projeto para outro com agentes ("copie X e adapte para Y"), espere divergência e bugs replicados; planeje uma auditoria/normalização depois. [A]
3. O que é específico de cada caso (no exemplo, qual byte patchear) fica no projeto e entra no framework como dado, não como código. [A]
4. Ciclo de evolução: migrar os projetos para a nova versão → a migração expõe bug/lacuna no framework → corrigir e lançar → migrar de novo. O projeto novo ensina o framework, e o framework melhora os velhos. [A]
5. Toda correção de bug começa com um teste que falha no código antigo; depois reverta a correção temporariamente para confirmar que o teste falha sem ela (muitos "testes de regressão" passavam dos dois jeitos). [A]
6. Teste o comportamento, com a ferramenta real sempre que existir: o teste do xdelta conferia a lista de argumentos errada e passava. [A]
7. Teste a fiação de ponta a ponta (opção → arquivo de config → efeito real), escreva testes como histórias do usuário e use entradas hostis (espaços, apóstrofo, acento, CRLF, BOM, arquivo truncado). [A]
8. Use snapshots dourados de tudo que o sistema produz (help, configs, variáveis, patches): qualquer byte mudado vira revisão. Não grave número de versão no snapshot (quebrou releases). [A]
9. Rode testes e até o sistema real sem tela (headless) por padrão; evidência vem de log, código de saída, arquivos e capturas. Só abra janela quando um humano precisar julgar, e avise antes o que olhar. [A]
10. Dê ao agente acesso para rodar o sistema de verdade e só fazer commit quando o resultado real confirmar; logs podem mentir (o log dizia que os overrides estavam certos e não estavam). [A]
11. Quando houver crash, mande o agente analisar o dump com `gdb`/`winedbg`; ele acha a instrução e a causa com precisão. [A]
12. Errar de primeira é normal (no Screamer, duas correções erradas antes da certa); o que importa é commit só com confirmação e teste que impede a volta do erro. [A]
13. Um revisor independente (outra sessão/agente) pega correções "seguras" que estão erradas ("o mais novo ganha" apagava backups restaurados). [A]
14. Transforme erros recorrentes detectáveis em regras de verificação automática na CI (o `launcher-check` com 33 regras, cada uma com motivo e correção). [A]
15. CI obrigatória: formatação, lint, testes no alvo real (Windows dentro do Wine), checagem de importações, auditoria de dependências, empacotamento; release só com CI verde, com `SHA256SUMS`, atestado de proveniência e notas do CHANGELOG. [A]
16. Estruture o repositório para qualquer agente: `AGENTS.md` como porta de entrada (tabela tarefa → playbook + regras fáceis de esquecer), `CLAUDE.md` só apontando para ele, playbooks em Markdown puro, `docs/STANDARDS.md` obrigatório, skills como ponteiros finos para os playbooks. [A]
17. Defina pontos de checagem humanos no playbook: (1) o que a pesquisa encontrou; (2) problemas que serão resolvidos; (3) opções oferecidas ao usuário; (4) o que foi verificado no sistema real (registrado em arquivo). [A]
18. Regras que o agente segue sem lembrar: nunca modificar os dados originais do usuário; identificar versões por hash e nunca agir no chute em versão desconhecida; pesquisar soluções existentes da comunidade antes de escrever código; registrar decisões do dono com data; não publicar (push, release, post) sem aprovação. [A]
19. Testes headless não pegam tudo: use o sistema no ambiente real do usuário no fim (monitor em retrato e desktop dele revelaram dois bugs). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Desenhar framework antes do primeiro app é o caminho errado | Resolve o problema imaginado, erra o real | Atemporal (ele defende há anos) | Sim |
| Código de IA não precisa ser slop | >1.200 testes, 9 de 10 projetos com ≥85% de cobertura; ~1 linha de teste para 2 de produção | nov/2026 | Sim |
| Código gerado com IA e boas técnicas é superior ao do dev humano médio | Humano médio "briga contra escrever teste" | Opinião forte | Polêmico, mas sustentado pelos números dele |
| Com agentes, o ciclo de meses cabe em dias | SDK em ~4,5 h, sobre ~1.000 commits anteriores | nov/2026 | Sim |
| O SDK é AI-first e agnóstico de agente | Funciona com Claude Code, Codex, opencode, Cursor | nov/2026 | Sim |
| Nenhum software está "pronto", mas este é bom o suficiente | Testado em 9 launchers, 11 jogos | nov/2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude, Codex, Antigravity (e outros) | Agentes usados nos launchers e no SDK | — | — | Terminal | Atual |
| REA (`npx rea-agents setup`) | MCP de engenharia reversa do Akita | Decompilar binários | — | — | Atual |
| Rust (+ alvos Windows, MinGW, lld) | Linguagem dos launchers e do SDK | — | GNU ld 2.47 (perdia importações): use lld | Linux → Windows | Atual |
| egui | Interface do launcher, testável sem tela | GUIs pequenas em Rust | — | Multiplataforma | Atual |
| Wine / Proton / DXVK | Rodar jogos de Windows no Linux; DXVK de 20 → 1000+ fps | — | `WINEDLLOVERRIDES` só no ambiente filho (usar registro) | Linux | Atual |
| gamescope (headless), PipeWire sink nulo | Rodar jogo sem tela para testes | Testes automatizados | — | Linux | Atual |
| gdb / winedbg (`WINEDEBUG=+loaddll`, `+module`) | Analisar dumps e carregamento de DLL | Crashes | — | Linux/Wine | Atual |
| AppImage, innoextract, Steam Runtime | Empacotar; extrair instalador GOG; bibliotecas antigas | — | — | Linux | Atual |
| distrobox-gaming | Container com o toolchain | Montar ambiente rápido | — | Linux | Atual |
| GitHub Actions (workflows reutilizáveis) | CI, release com hashes e proveniência | Sempre | — | — | Atual |

## Receitas e comandos
```bash
git clone https://github.com/akitaonrails/rea-launcher-sdk ~/Projects/rea-launcher-sdk
npx rea-agents setup                                  # REA (MCP)
~/Projects/rea-launcher-sdk/scripts/install-skills    # só para Claude Code
```
Prompt-modelo dele (estrutura reaproveitável para qualquer projeto com playbook) [A]: "Crie X usando o SDK em `<caminho>`. Leia o `AGENTS.md`, o `docs/STANDARDS.md` e o `docs/playbooks/<playbook>.md` e siga o playbook fase por fase. Os dados estão em `<caminho>` (só leitura, nunca copie pro repo). Pesquise as soluções da comunidade primeiro e me mostre o que encontrou antes de escrever código. Mantenha os testes headless. Não faça push nem publique nada sem me perguntar."
Fluxo de launcher novo [A]: pesquisa → scaffold (`new-launcher`, 66 arquivos) → implementação em passos na ordem definida → verificação por testes e no sistema real headless → checkpoints humanos → jogar no ambiente real → publicar com aprovação → contribuir de volta (rascunhos, só com aprovação).

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "vamos fazer uma plataforma genérica para todos os nossos sistemas", ele diria: faça dois ou três sistemas concretos primeiro e extraia depois. [A]
- Se o PM reportar um bug, ele faria o agente escrever o teste que falha, confirmar que falha sem a correção, corrigir e verificar no sistema real antes do commit. [A]
- Se o agente disser "funcionou" com base em log, ele exigiria evidência real (execução, arquivo, captura). [A]
- Se um erro se repetir, ele o transformaria em regra automática na CI. [A]
- Se o projeto for tocado por vários agentes, ele centralizaria as regras em `AGENTS.md` + playbooks + `STANDARDS.md`. [A]
- Antes de qualquer publicação ou ação irreversível, ele pararia e pediria aprovação do dono. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** é o melhor guia do lote para a LLM que programa com o PM: regras concretas de teste, verificação e pontos de decisão humana, todas aplicáveis a qualquer projeto (não só jogos).
- **Concordo em parte:** "superior ao dev humano médio" depende de um operador experiente desenhando os padrões e revisando; o PM, que não é dev, vai precisar que a LLM traga esses padrões por conta própria. [D]
- **Discordo / alternativa:** a regra "extraia depois de 3–5 projetos" pode ser cara para quem só vai fazer um ou dois sistemas; nesse caso, basta manter o código limpo e extrair módulos quando a segunda repetição aparecer. [C]

## Termos explicados para o PM
- **Framework/SDK:** base de código reaproveitável sobre a qual se constroem vários produtos.
- **AGENTS.md:** arquivo de instruções que todo agente de IA lê ao entrar no projeto.
- **Playbook:** roteiro passo a passo para um tipo de tarefa.
- **Snapshot dourado:** cópia "aprovada" de uma saída; o teste compara e acusa qualquer mudança.
- **Headless:** rodar sem tela, de forma automática.
- **Cobertura de testes:** porcentagem do código exercitada pelos testes.
- **CI:** robô que roda testes e verificações a cada mudança.
- **Dump de crash:** fotografia da memória no momento em que o programa quebrou.
- **Scaffold:** esqueleto inicial gerado automaticamente.

## Ligações
- Brincando de PC ports com Colin McRae 1 — https://akitaonrails.com/2026/10/29/brincando-de-pc-ports-com-colin-mcrae-1/
- Consertei vários jogos de corrida antigos usando IA — https://akitaonrails.com/2026/11/02/consertei-varios-jogos-de-corrida-antigos-usando-ia/
- Engenharia reversa com IA (REA) — https://akitaonrails.com/2026/10/13/engenharia-reversa-com-ia-a-adobe-morreu/
- Adicionando segurança de verdade nos seus apps GUI Linux vibecoded — https://akitaonrails.com/2026/11/06/adicionando-seguranca-de-verdade-nos-seus-apps-gui-linux-vibecoded/
