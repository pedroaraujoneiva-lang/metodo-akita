# Terminando Minha Maratona de IA: Sucesso ou Fracasso?

- **Fonte:** https://akitaonrails.com/2026/05/14/terminando-maratona-ia-sucesso-ou-fracasso/
- **Data:** 14/05/2026 · **Tipo:** ensaio (balanço da maratona de vibe coding)
- **Situação em 2026:** Atual · balanço de 500+ horas e 24 repositórios (fev–mai/2026); a conclusão "IA acelera quem você é" e a autoavaliação honesta de cada projeto são referência para calibrar expectativas.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Dá para programar 100% com Codex ou Claude Code, mas vibe coding 16 horas por dia sem revisar commit a commit sempre gera "slop": dos 24 projetos, nenhum é 10/10, só os 2–3 feitos com "Agile Vibe Coding" (XP, CI, revisão) prestam, e IA reflete e acelera o programador que você já é.

## Quando a LLM deve consultar este cartão
- Calibrar expectativas do PM sobre o que um agente entrega sem revisão.
- Decidir quanto rigor aplicar (protótipo descartável vs produto que cobra de cliente).
- Escolher assinatura vs pagar por token, e modelo principal (retrato de mai/2026).
- Avaliar a maturidade de um projeto pelo uso real e feedback.

## Regras práticas
1. Defina o objetivo antes do rigor: protótipo para testar uma ideia pode ser "meia-boca"; produto que vai cobrar de usuários exige 10x mais cuidado (revisão commit a commit, PR a PR). [A]
2. Volume forçado gera slop: não adianta 16 h/dia; revise manualmente o que vai ficar. [A]
3. O jeito certo é "Agile Vibe Coding": XP e engenharia normal (métricas, monitoramento, CI, testes). Sem isso, o projeto vira descartável. [A]
4. Use Codex ou Claude Code num plano de assinatura subsidiado; não pague por token. Produtividade realista: ~5x (no máximo 10x, com slop junto). [A]
5. Modelos mais baratos (Kimi K2.6, DeepSeek V4 Pro) piorariam ainda mais projetos já fracos ("abaixo de 5 virariam abaixo de 2"). [A]
6. Linguagens/frameworks populares rendem mais com agentes: Rails foi suave; Flutter avança com atrito; Tauri ruim; Crystal "BEM ruim". [A]
7. Projeto sem usuário está morto: só uso real revela bugs; o "terminei" é a versão 0.1, e daí vêm refatorações e mudanças de arquitetura. Software nunca acaba. [A]
8. Para aprender, faça muitos projetos, a maioria para jogar fora; publique sem vergonha; os bons emergem e atraem contribuidores. [A]
9. Prova de qualidade é alguém pagar pelo produto, não você dizer que é bom. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "IA não substitui um bom programador. IA reflete e acelera quem você é." | Projetos descartáveis saíram meia-boca, mais rápido | mai/2026 | Sim |
| Codex/Claude Code em assinatura sustentam programação diária | 500+ h | mai/2026 | Sim (modelos mudam) |
| Notas dos próprios projetos: ai-jail 8, akitando-news 8, blog 7, FrankMD 7, easy-ffmpeg 7; distrobox-gaming, benchmark, FrankMega 5; FrankYomik e NW-Omarchy 4; frank_investigator, frank_fbi, frank_karaoke 3; FrankSherlock 2; FrankClaw, fork shadPS4, easy-subtitle 1 | Estabilidade e uso | mai/2026 | Retrato |
| Crystal foi BEM ruim com LLMs | Experiência | mai/2026 | Contrasta com o entusiasmo de mar/2026 (ver tensões) |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Code, Codex (planos Max/Pro) | Programar diariamente com agente | Sempre, em assinatura | Pagar por token | — | Atual |
| Kimi K2.6, DeepSeek V4 Pro | Alternativas baratas | — | Projetos sem revisão | API | Datados |
| Rails | Stack mais suave com agentes | — | — | — | Atual |
| Flutter, Tauri, Crystal | Testados | — | Crystal/Tauri com agentes (experiência dele) | — | Atual |
| ai-jail | Sandbox para agentes (8/10, recomendado) | Rodar agente com shell | — | Linux/macOS | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser lançar algo para clientes pagantes, ele exigiria XP completo e revisão de cada mudança. [A]
- Se o PM quiser só validar uma ideia, ele aceitaria um protótipo rápido e descartável, sem apego. [A]
- Se o PM perguntar qual stack usar com agente, ele tenderia para uma popular e convencional (ex.: Rails) em vez de nichos. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** "IA acelera quem você é"; protótipo vs produto; software nunca acaba.
- **Concordo em parte:** para um PM não desenvolvedor, a "revisão commit a commit" precisa ser feita por testes, CI e um agente revisor, já que ele não lê código; isso torna o rigor de XP ainda mais essencial. [C]
- **Discordo / alternativa:** "não pague por token" vale para uso individual intenso; para automações em servidor, a API por token é o caminho (e os termos das assinaturas costumam proibir uso automatizado). [C]

## Termos explicados para o PM
- **Slop:** código "lixo" gerado em volume, que funciona mal ou é difícil de manter.
- **Vibe coding:** programar descrevendo o que se quer ao agente, sem escrever o código.
- **Agile Vibe Coding:** o nome irônico dele para vibe coding com disciplina de engenharia (XP).
- **One-off:** feito uma vez, para jogar fora.

## Ligações
- 37 dias de imersão (conclusão de março): https://akitaonrails.com/2026/03/05/37-dias-de-imersão-em-vibe-coding-conclusão-quanto-a-modelos-de-negócio/
- Software Nunca Está "Pronto": https://akitaonrails.com/2026/03/01/software-nunca-esta-pronto-4-projetos-a-vida-pos-deploy-e-por-que-one-shot-prompt-e-mito/
- Clean Code pra Agentes de IA: https://akitaonrails.com/2026/04/20/clean-code-para-agentes-de-ia/
- Easy-subtitle (agora nota 1): https://akitaonrails.com/2026/03/07/portando-10-mil-linhas-de-python-pra-crystal-com-claude-easy-subtitle/
