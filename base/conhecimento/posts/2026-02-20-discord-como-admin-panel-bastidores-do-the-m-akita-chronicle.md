# Discord como Admin Panel | Bastidores do The M.Akita Chronicles

- **Fonte:** https://akitaonrails.com/2026/02/20/discord-como-admin-panel-bastidores-do-the-m-akita-chronicles/
- **Data:** 20/02/2026 · **Tipo:** tutorial técnico (série, parte 6)
- **Situação em 2026:** Atual · bot de chat como interface operacional, com padrões de arquitetura e "nunca falhar em silêncio".
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Para um time de uma pessoa, um bot de Discord substitui o painel admin web (autenticação, celular, notificações vêm de graça); com Parser → Dispatcher → Job, reações como status, embeds como dashboard, comandos nativos com autocomplete, ferramentas de LLM, rastreio de custo e, principalmente, erros que aparecem na interface em vez de sumir.

## Quando a LLM deve consultar este cartão
- O PM precisa operar um sistema pequeno no dia a dia (curadoria, aprovação, monitoramento).
- Projetar um bot (Discord, Slack, Telegram) ou qualquer interface de comandos.
- Tratar erros de integrações externas.

## Regras práticas
1. Use o canal onde você já está (Discord) como admin para operações de comando/resposta; para formulários de muitos campos, operações em massa, gráficos ou fluxos de aprovação longos, use web/script/BI. [A]
2. Separe camadas: runner burro (só fala com o Discord) → parser que devolve objetos tipados → dispatcher → jobs/serviços; nenhuma regra de negócio no runner. [A]
3. Dê feedback imediato: reação de recebido, de processando, de erro; para tarefas lentas, mensagem "Thinking..." substituída pelo resultado. [A]
4. Use comandos nativos (Application Commands) com descrições, parâmetros tipados, dropdowns e anexos; registre handlers antes de conectar e os comandos no evento `ready` (idempotente); escopo por servidor para propagação imediata. [A]
5. Referencie itens por hash estável, não por posição na lista (que muda ao apagar); contexto por canal com expiração. [A]
6. Autorização simples: lista de IDs de admin para comandos destrutivos. [A]
7. Dê ferramentas ao LLM (gerar imagem, buscar na web, ler página) e deixe-o escolher; memória de conversa por usuário e personalidade, com limites (sessões, TTL, mensagens) e comando para limpar. [A]
8. Registre tokens e custo de cada chamada de IA e exponha num comando. [A]
9. **Nunca falhe em silêncio:** `return []` em erro esconde o problema; logue o código HTTP e avise no canal quando um job não trouxe dados ("rescue => [] não é tratamento de erro, é ocultação de erro"). [A]
10. Comunicação entre apps por HTTP com token compartilhado, "dispara e esquece" com resgate de erro, para uma app não travar por causa da outra. [A]
11. Respeite limites da plataforma: tamanho de embed (truncar antes), rate limit por rota, intent de conteúdo de mensagem habilitado. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Discord é "a melhor interface CRUD para um time de uma pessoa" | Auth, mobile, push grátis | 2026 | Para uso interno, sim |
| A melhor admin UI é a que não precisa de deploy separado | — | 2026 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| discordrb (fork shardlab 3.7.2) | Bot Discord em Ruby | Ruby | — | — | Atual |
| ruby_llm | LLM com tools e histórico em Ruby | Rails | — | — | Atual |
| Brave Search API, Gemini (imagens) | Ferramentas do LLM | — | — | API | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um painel admin para um sistema pessoal, ele avaliaria um bot no app de chat que o PM já usa. [D]
- Ao revisar código de integração, ele procuraria `rescue`/`return []` silenciosos e exigiria log + aviso visível. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** arquitetura em camadas e a regra de nunca falhar em silêncio (vale para qualquer projeto).
- **Atenção [C]:** dados sensíveis passando por plataforma de terceiros (Discord) exigem cuidado; não use para dados pessoais de clientes.

## Termos explicados para o PM
- **Dispatcher:** peça que recebe um comando e decide qual rotina executar.
- **Embed:** cartão formatado numa mensagem do Discord.
- **Tool calling:** o modelo pede para executar uma função (buscar, gerar imagem).
- **Fire and forget:** enviar sem esperar resposta.

## Ligações
- Jobs Assíncronos que sobrevivem ao Caos · https://akitaonrails.com/2026/02/19/jobs-asssincronos-que-sobrevivem-ao-caos-bastidores-do-the-m-akita-chronicles/
- Web Scrapping em 2026 · https://akitaonrails.com/2026/02/18/web-scrapping-em-2026-bastidores-do-the-m-akita-chronicles/
