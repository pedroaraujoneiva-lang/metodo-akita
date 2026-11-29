# Consertando o Demo de Chat do DHH no Rails 5

- **Fonte:** https://akitaonrails.com/2015/12/28/consertando-o-demo-de-chat-do-dhh-no-rails-5/
- **Data:** 28/12/2015 · **Tipo:** post (revisão de código)
- **Situação em 2026:** Datado · a regra "ação de WebSocket deve ser curta, trabalho pesado vai para job" e a aversão a callbacks de model continuam úteis; mas o temor de travar o reactor do EventMachine não se aplica ao Action Cable lançado (que trocou EventMachine por nio4r e roda as ações num pool de threads), e as restrições de Unicorn/JRuby/Windows sumiram.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
No demo de Action Cable do DHH, o channel grava no banco dentro da ação do WebSocket e um callback `after_create_commit` do model dispara o broadcast; o Akita propõe chamar o job direto do channel, gravar e transmitir dentro do job, e remover o callback.

## Quando a LLM deve consultar este cartão
- Implementar chat/notificações com Action Cable ou outro WebSocket.
- Decidir se usa callbacks de model (`after_create`, `after_commit`) para efeitos colaterais.
- Decidir o que roda na requisição/ação e o que vai para background job.

## Regras práticas
1. Ações de WebSocket devem ser curtas e leves; operações bloqueantes (gravar no banco) não deveriam ficar ali. [A]
2. "Tudo que entra no channel deveria ser assíncrono": enfileire um job e retorne. [A]
3. Evite callbacks de model para disparar efeitos colaterais (jobs, broadcasts, e-mails): "fuja desses como da peste". Coloque a orquestração num lugar explícito (job, serviço). [A]
4. Model limpo: sem callbacks escondidos. [A]
5. Não migre para versão beta do framework com pressa; verifique compatibilidade de servidor e plataforma. [A]
6. Se não puder migrar, use Pusher ou um servidor próprio (o clone em Elixir). [A]
7. Ele próprio admite que não mediu as duas soluções; antes de adotar a mudança, meça. [A admissão · D regra, coerente com "meça antes e depois" do post do Heroku]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Action Cable é excelente para apps pequenos e médios, no lugar de Node.js | Acesso total ao Rails | Rails 5 beta 1 | Sim |
| Gravar no banco dentro do channel trava o reactor do EventMachine | Banco é pesado sob carga | Beta 1 | Superado: a versão final executa ações em pool de threads [C] |
| Callbacks de model são "horríveis" | Efeitos colaterais escondidos | 2015 | Controverso; DHH/37signals seguem usando; a comunidade divide-se [C] |
| A solução do DHH "vai engasgar" quando o banco virar gargalo | Intuição | 2015 | Não medido, por admissão dele |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Action Cable | WebSocket integrado ao Rails | Apps pequenos/médios com tempo real | Volume muito alto (AnyCable) [C] | Rails 5+ | Atual (com Turbo Streams) [C] |
| ActiveJob | Jobs em background | Trabalho fora da ação | — | Rails | Atual |
| `ApplicationController.renderer` | Renderizar partial fora do controller | Broadcast de HTML | — | Rails 5+ | Atual |
| CoffeeScript | JS do demo | — | Hoje | Rails 5 | Obsoleto no Rails [C] |
| EventMachine / Faye | Base do beta | — | Hoje | Ruby | Removidos do Action Cable antes do 5.0 final [C] |

## Receitas e comandos
Mudança proposta (Rails 5 beta):
```ruby
# channel
def speak(data)
  MessageBroadcastJob.perform_later data['message']
end
# job
def perform(data)
  message = Message.create! content: data
  ActionCable.server.broadcast 'room_channel', message: render_message(message)
end
# model
class Message < ApplicationRecord; end
```

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "salvar e avisar todo mundo quando chegar mensagem", ele faria um job explícito que salva e transmite, sem callback no model. [A]
- Se a LLM propuser `after_create` para mandar e-mail ou notificação, ele preferiria chamada explícita num job/serviço. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** efeitos colaterais explícitos são mais fáceis de entender e testar; trabalho pesado fora do caminho crítico.
- **Concordo em parte:** mover a gravação para o job tem custo: se o job falhar, a mensagem se perde; a ordem das mensagens pode mudar; o usuário não recebe erro de validação. Alternativa: gravar rápido na ação e só o broadcast ir para o job. [C]
- **Discordo / alternativa:** em Rails 7/8, `broadcasts_to` (Turbo) usa callbacks de propósito e é o padrão oficial; para CRUD simples, aceitar o padrão do framework reduz código. Ganha simplicidade, perde explicitude. [C]

## Correções
| No original | Correto |
|---|---|
| Ação do channel processada "dentro do reactor loop do EventMachine" | No Action Cable 5.0 final, as ações rodam num pool de threads de workers; o EventMachine foi removido [C] |
| "Rails 5 exclui Unicorn, JRuby e MRI no Windows" | Válido só para o beta 1; resolvido no lançamento [C] |
| Arquivos `.coffee` mostrados em bloco marcado como `ruby` | São CoffeeScript |

## Termos explicados para o PM
- **Action Cable:** parte do Rails que cuida de WebSockets.
- **Channel:** "sala" no servidor onde chegam e saem mensagens de tempo real.
- **Callback de model:** código que roda sozinho quando um registro é criado/salvo; prático, mas esconde efeitos.
- **Reactor/event loop:** laço único que atende muitos eventos; se uma tarefa demora, trava os outros.

## Ligações
- Ex Pusher Lite - Parte 1: https://akitaonrails.com/2015/12/09/ex-pusher-lite-parte-1-phoenix-channels-e-aplicacoes-rails/
- Soluções para um Mundo Assíncrono/Concorrente: https://akitaonrails.com/2013/12/23/solucoes-para-um-mundo-assincrono-concorrente/
- [Heroku Tips] Usando Followers do Heroku Postgresql (meça antes e depois): https://akitaonrails.com/2014/11/10/heroku-tips-usando-followers-do-heroku-postgresql/
