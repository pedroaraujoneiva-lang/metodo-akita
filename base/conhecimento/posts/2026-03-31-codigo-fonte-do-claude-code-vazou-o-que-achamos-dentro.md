# O código fonte do Claude Code vazou. O que achamos dentro.

- **Fonte:** https://akitaonrails.com/2026/03/31/codigo-fonte-do-claude-code-vazou-o-que-achamos-dentro/
- **Data:** 31/03/2026 (atualizado 02/04/2026) · **Tipo:** post (análise de notícia + engenharia de software)
- **Situação em 2026:** Atual · as lições de processo de release, arquitetura de memória e CLAUDE.md seguem úteis; detalhes do produto (flags, limites, bugs de cache) são de mar/2026 e provavelmente mudaram.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O vazamento (um source map esquecido no pacote npm) mostrou features escondidas, uma boa arquitetura de memória em camadas e código de baixa qualidade; para o Akita, prova que velocidade sem disciplina de engenharia (XP, revisão, limites de complexidade no CI) gera "spaghetti", até na empresa que vende a ferramenta.

## Quando a LLM deve consultar este cartão
- Configurar processo de release/publicação de pacote (npm, Docker, binários).
- Escrever ou melhorar um `CLAUDE.md`/`AGENTS.md` para o projeto do PM.
- Projetar memória persistente para agente.
- Discutir qualidade de código gerado por IA e limites de complexidade.
- Questões de "clean room" e reimplementação de software de terceiros.

## Regras práticas
1. Em todo pipeline de release, exclua artefatos internos (`*.map` no `.npmignore`), desligue source maps de produção e tenha um check no CI que bloqueia a publicação se o pacote contiver `.map` (ou segredo). Revisão antes de publicar. [A]
2. Ponha limites de complexidade no CI (complexidade ciclomática, tamanho de função; ele cita ~50 linhas como gatilho para quebrar). Código gerado por IA sem isso vira acúmulo. [A]
3. Disciplina de XP com agentes: incrementos pequenos, testes a cada passo, revisão antes de commitar, refatoração contínua. [A]
4. O `CLAUDE.md` na raiz é lido inteiro e injetado no prompt de sistema: é onde se controla o agente. Escreva regras mecânicas que compensem os limites da ferramenta [A]:
   - verificar após editar (compilador de tipos e linter) antes de declarar sucesso;
   - reler o arquivo antes de editar;
   - ler arquivos grandes em pedaços (havia limite de 2.000 linhas por leitura e 50 mil caracteres por resultado);
   - assumir que resultados longos podem ter sido truncados;
   - quebrar trabalho grande em fases ou subagentes.
5. Memória de agente em camadas: um índice curto sempre carregado (ponteiros, não fatos), arquivos de tópico buscados sob demanda, transcrições só pesquisadas com grep. Escreva primeiro no tópico, depois atualize o índice; mantenha o índice pequeno (< 200 linhas). [A]
6. Trate memória como pista, não como verdade: pode estar velha; verifique antes de confiar. Não guarde o que é derivável do código (arquitetura, histórico git). [A]
7. Consolidação periódica (o "Dream"): datas relativas viram absolutas, fatos contraditos são apagados, subagente de consolidação só com leitura. [A]
8. Limite repetição de falhas: um teto de falhas consecutivas (3) evitaria ~250 mil chamadas de API desperdiçadas por dia. [A]
9. "Clean room" de verdade = um time escreve especificação a partir do original, outro time isolado implementa. Reescrever olhando o código vazado é zona cinzenta. [A]
10. Segurança por obscuridade (hash não criptográfico com semente embutida) cai assim que o código aparece. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| O vazamento era evitável com práticas básicas | 4 medidas simples de release | mar/2026 | Sim |
| Código do Claude Code é "spaghetti de staff engineer" | Função de 3.167 linhas, 12 níveis de aninhamento | mar/2026 | Sobre aquele snapshot |
| Isso vindica o "vibe coding disciplinado" dele | XP funciona desde os anos 2000 | — | Sim |
| A memória em camadas é elegante | Índice como mapa, memória como pista | — | Sim |
| Bloquear clientes de terceiros por DRM no transporte | Guerra contra OpenCode etc. | jan–abr/2026 | Contexto histórico |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Code | Agente de código da Anthropic | Uso diário dele | — | Terminal | Atual (versões mudam) |
| Codex | Agente da OpenAI | Quando acaba a cota do Claude | — | Terminal | Atual |
| OpenCode | Agente open source multi-modelo | Usar vários provedores | Com assinatura Claude (proibido pelos termos) | Terminal | Atual |
| Bun | Runtime JS que empacota o Claude Code | — | — | — | Atual |
| npm `.npmignore` | Excluir arquivos do pacote | Sempre em release | — | — | Atual |
| Claw-Code, free-code | Reimplementação/fork pós-vazamento | — | Risco jurídico | — | Conferir situação |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser publicar um pacote ou imagem, ele exigiria um check automático do conteúdo do artefato antes de publicar. [D]
- Se o código gerado pelo agente estiver crescendo em funções gigantes, ele pararia para refatorar e colocaria limite no CI. [A]
- Se o PM pedir um agente que "lembre das coisas", ele usaria índice + tópicos + verificação, não "joga tudo num banco vetorial". [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** processo de release, limites de complexidade, CLAUDE.md como alavanca, memória como pista.
- **Concordo em parte:** julgar a engenharia de uma empresa por um snapshot vazado e por notas de outro LLM (6,5/10) é frágil; os limites e números citados vêm de threads de terceiros. [C]
- **Discordo / alternativa:** a LLM não deve ajudar a contornar mecanismos de autenticação ou termos de uso de serviços (por isso este cartão não reproduz detalhes do bypass). [C]

## Termos explicados para o PM
- **Source map:** arquivo que liga o código "compactado" ao código original; útil para depurar, perigoso se publicado.
- **Feature flag:** chave que liga/desliga uma funcionalidade sem mudar o código.
- **Complexidade ciclomática:** medida de quantos caminhos diferentes um trecho de código tem; quanto maior, mais difícil de testar.
- **DMCA:** lei americana usada para pedir remoção de conteúdo protegido.
- **Clean room:** reescrever um software sem ter visto o código original, para evitar cópia.

## Ligações
- Reescrevi o OpenClaw em Rust (FrankClaw): https://akitaonrails.com/2026/03/16/reescrevi-o-openclaw-em-rust-funcionou-frankclaw/
- Clean Code pra Agentes de IA: https://akitaonrails.com/2026/04/20/clean-code-para-agentes-de-ia/
