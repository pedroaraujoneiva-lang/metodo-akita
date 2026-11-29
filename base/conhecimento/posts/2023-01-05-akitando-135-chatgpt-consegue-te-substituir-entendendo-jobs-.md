# [Akitando] #135 - ChatGPT Consegue te Substituir? | Entendendo Jobs Assíncronos

- **Fonte:** https://akitaonrails.com/2023/01/05/akitando-135-chatgpt-consegue-te-substituir-entendendo-jobs-assincronos/ · vídeo https://www.youtube.com/watch?v=Yl-hlwhj2B0
- **Data:** 05/01/2023 · **Tipo:** transcrição Akitando #135
- **Situação em 2026:** Atual (parte técnica) / Histórico (parte sobre ChatGPT) · upload direto para S3 e jobs assíncronos continuam o padrão; a avaliação "ChatGPT é júnior, sênior só em 50 anos" foi revista pelo próprio Akita em 2026, mas a tese "quem sabe pedir é quem aproveita" ficou.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Tarefa pesada e de duração imprevisível não fica dentro da requisição web nem numa Promise: vai para fila com workers; e a IA só gera a arquitetura certa quando quem pede já sabe o que pedir.

## Quando a LLM deve consultar este cartão
- Implementar upload de arquivos (imagens, vídeos, documentos) numa aplicação web.
- Decidir entre Promise/async/thread e fila de jobs (Bull/BullMQ, Sidekiq, Solid Queue, Kafka).
- Processar imagem/vídeo no servidor.
- Explicar ao PM por que "funciona na minha máquina" não é "pronto para produção".
- Calibrar como pedir código a uma IA (prompt com contexto e requisitos não-funcionais).

## Regras práticas
1. Um endpoint web deve responder rápido (idealmente < 100 ms); qualquer coisa que segure o processo mais que isso reduz requisições por segundo e encarece a infraestrutura. [A]
2. Para upload de arquivos de usuários, não grave no disco local do servidor: com vários servidores atrás de um balanceador, os outros não acham o arquivo. Mande direto para um storage de objetos (S3 ou similar) com URL pré-assinada. [A]
3. A URL pré-assinada deve expirar rápido (ex.: 60 s); se vazar sem expiração, qualquer um enche seu bucket e sua fatura. [A]
4. Gere a chave do objeto de forma única (hash aleatório ou prefixo com timestamp) para não sobrescrever arquivo de outro usuário. [A]
5. Mostre barra de progresso em upload grande; o usuário precisa saber se está lento ou travado. [A]
6. Processamento pesado e de duração variável (crop, conversão, transcodificação) vai para job assíncrono em servidor separado, via fila (Bull com Redis no Node; Kafka em Java). Isso não reduz o custo total; torna previsível e gerenciável. [A]
7. Promise/async/thread serve para tarefas curtas e previsíveis (mandar log, notificação). Quando a duração varia muito, use fila. [A]
8. Configure retry com backoff exponencial (1 s, 2 s, 4 s) e limite de tentativas; nunca retente imediatamente, e em erro sistêmico prefira marcar falha, corrigir e reprocessar a fila. [A]
9. Workers precisam de desligamento gracioso (terminar o job atual antes de reiniciar no deploy) e de um painel de monitoramento. [A]
10. Enquanto o job roda, devolva a página com um "processando" e atualize depois por WebSocket ou polling. [A]
11. Não reinvente a roda: use a ferramenta madura (ImageMagick) em vez de escrever processamento de imagem na mão. Quando o trabalho pesado é feito por um binário em C ou por rede, a linguagem da aplicação quase não importa. [A]
12. Ao pedir código a uma IA, especifique a arquitetura (URL pré-assinada, fila, tamanho de imagem). Ela faz o mais simples e assume padrões arbitrários (ex.: crop 200x200 numa foto 8K). Revise antes de usar e adapte ao padrão do projeto (ex.: componente React em vez de JS solto). [A]
13. Código gerado por IA costuma vir incompleto (faltou configurar Redis, `ProducerFactory` do Kafka). Quem conhece a documentação percebe e completa; quem não conhece, não. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| ChatGPT substitui o júnior inexperiente, não o sênior | Faz o simples sem questionar requisitos | Dez/2022, ChatGPT 3.5 | Em parte: em 2026 agentes fazem perguntas e planejam, mas ainda dependem de quem sabe revisar (ver cartões de 2026) [D] |
| Substituir um bom sênior levaria "uns 50 anos" | Erra com convicção, não sabe que errou | 2023 | Prazo superado; ele mesmo mudou de tom em 2026 [D] |
| Empolgação com ChatGPT é inversamente proporcional ao conhecimento | Leigo vê mágica, especialista vê ferramenta útil com ressalvas | 2023 | Sim, como heurística |
| Para amador, ChatGPT é ferramenta de estudo; nada vai para o mundo real sem especialista | Não tem como saber se a resposta está errada | 2023 | Sim |
| Treinar modelo grande é inacessível; programadores vão consumir modelos prontos | Custo de milhões, petabytes, GPUs | 2023 | Sim para modelos de fronteira; ajuste fino pequeno ficou acessível [C] |
| Pede sempre em inglês | Modelo em inglês é o mais bem treinado | 2023 | Diferença diminuiu muito em 2026 [C] |
| Usa IA para tarefas mundanas: testes unitários, exemplos de código | Mais rápido que Google/StackOverflow | 2023 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| AWS S3 + URL pré-assinada | Upload direto do navegador para o storage | Qualquer app com upload de usuário | Serviço cujo núcleo é armazenamento e tem infra própria | Nuvem | Atual (também R2, MinIO etc.) [C] |
| NGINX | Proxy na frente da app; segura uploads lentos | Sempre na frente da app | — | Linux | Atual |
| NFS | Volume compartilhado entre servidores | Alternativa ao S3 | Quando precisa de backup/durabilidade fácil | Linux | Atual, menos usado |
| Bull (Node) + Redis | Fila de jobs e workers | Jobs pesados em Node | — | Node.js | Sucessor é BullMQ [C] |
| Matador / bull-ui | Painel de monitoramento da fila | Operação | — | Web | Verificar manutenção [C] |
| Apache Kafka + Spring Boot | Fila/streaming em Java | Java, alto volume | Projeto pequeno (complexo de configurar) | JVM | Atual |
| ImageMagick | Processar imagens (crop, convert) | Sempre que manipular imagem | — | Linux/macOS/Windows | Atual (libvips é alternativa mais leve) [C] |
| `aws-sdk` v2 (JS) | Cliente S3 | — | Código novo | Node | Substituído pelo AWS SDK v3 [C] |
| ChatGPT, GitHub Copilot | Gerar código mundano | Por quem sabe revisar | Por quem não sabe avaliar | — | Muito evoluídos; agentes em 2026 |

## Receitas e comandos
Fluxo de upload "de verdade" (Node/Express, 2023):
1. `GET /upload`: o servidor gera chave única e pede à AWS uma URL pré-assinada (`s3.getSignedUrl('putObject', {Bucket, Key, Expires: 60})`), e renderiza o formulário apontando `action` para ela.
2. O navegador envia o arquivo direto para o S3, com barra de progresso via `XMLHttpRequest.upload.onprogress`.
3. Ao terminar, o JS chama um endpoint que só enfileira um job (`queue.add({objectKey})`) e responde OK.
4. Um worker em outro servidor baixa do S3, faz crop/convert com ImageMagick, sobe para outro bucket; retry com backoff exponencial; avisa o front por WebSocket/polling.
(SDK v2 da AWS; em 2026 use o v3 e BullMQ. [C])

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "um formulário de upload", ele perguntaria antes: arquivos pesados? quem usa? onde guardar? pode ir direto para o S3? precisa de barra de progresso? [A]
- Se o PM perguntar "posso só usar async/await em vez de fila?", ele diria que sim para coisa curta e previsível, e fila para coisa longa e variável. [A]
- Se for um script só para uso pessoal, local, ele não colocaria fila nenhuma: Promise ou child process basta. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** toda a parte de arquitetura (upload direto, fila, retry, graceful shutdown).
- **Concordo em parte:** "a IA não questiona requisitos". Em 2026, agentes em modo de planejamento fazem perguntas; mas o padrão de pedir o mínimo e devolver o mais simples continua, e o próprio Akita em 2026 enfatiza dar contexto e revisar.
- **Discordo / alternativa:** o prazo de "50 anos". Ver a evolução nos cartões de 2025-2026. Para Rails em 2026, o próprio Akita usa Solid Queue em vez de Redis (ver cartão de jobs do M.Akita Chronicles).

## Correções
| No original | Correto |
|---|---|
| "OpenAI do Elon Musk" | Musk saiu do conselho da OpenAI em 2018 |
| Promise + await "delega ao SO" a operação do ImageMagick | Depende da biblioteca: o `imagemagick` do npm chama um processo filho (`convert`), por isso não bloqueia o event loop; CPU pesada em JS puro bloquearia mesmo com Promise [C] |
| 60 MB a 10 Mbit/s = 480 s | Correto (60 × 8 = 480 Mbit) |

## Termos explicados para o PM
- **Job assíncrono:** tarefa que é colocada numa fila para ser feita depois, por outro programa (worker), sem deixar o usuário esperando.
- **URL pré-assinada:** um link temporário, com permissão embutida, que deixa o navegador mandar o arquivo direto para o storage.
- **Backoff exponencial:** esperar cada vez mais (1 s, 2 s, 4 s...) entre tentativas para não piorar um problema.
- **Graceful shutdown:** desligar só depois de terminar o que estava fazendo, como desligar o PC pelo menu em vez de puxar da tomada.
- **Event loop:** o "atendente único" do Node.js que alterna entre tarefas enquanto espera disco e rede.

## Ligações
- [Akitando #83] cursos, low-code e GPT-3 · https://akitaonrails.com/2020/08/28/akitando-83-akita-quais-cursos-voce-recomenda-e-o-low-code-e-o-gpt-3/
- Jobs Assíncronos que sobrevivem ao Caos (2026) · https://akitaonrails.com/2026/02/19/jobs-asssincronos-que-sobrevivem-ao-caos-bastidores-do-the-m-akita-chronicles/
