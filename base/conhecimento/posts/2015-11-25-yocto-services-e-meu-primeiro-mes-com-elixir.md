# "Yocto Services"! E o Meu Primeiro Mês com Elixir!

- **Fonte:** https://akitaonrails.com/2015/11/25/yocto-services-e-meu-primeiro-mes-com-elixir/
- **Data:** 25/11/2015 · **Tipo:** ensaio + relato de estudo
- **Situação em 2026:** Atual (modelo mental) · Datado (código `Supervisor.Spec`) · pensar em processos BEAM como "serviços" internos supervisionados segue sendo o jeito certo de desenhar apps Elixir.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Se microsserviços são RPC com outro nome, cada processo Elixir supervisionado é um "Yocto Service" dentro da própria VM: recursos externos viram GenServers sob supervisores, transformações puras ficam em módulos comuns, e uma parte que cai (ex.: o Repo do banco) é reiniciada sem derrubar o resto.

## Quando a LLM deve consultar este cartão
- Desenhar a arquitetura de um app Elixir/Phoenix: o que vira processo, o que vira módulo.
- O PM propõe microsserviços e a stack é (ou pode ser) Elixir.
- Planejar estudo intensivo de uma linguagem nova.

## Regras práticas
1. Tudo que lida com recurso externo (arquivo, rede, banco) vira um GenServer. [A]
2. Todo GenServer roda sob um Supervisor com estratégia de reinício definida. [A]
3. Dimensione o número de processos pelo recurso: não abra mais workers de banco do que conexões que o banco aceita; para arquivos, poucos workers processando lotes. Use pool. [A]
4. Não capture erros com try/catch dentro do worker; deixe crashar e o supervisor repor. [A]
5. Transformações sem efeito colateral (ex.: parsear HTML em lista) ficam em módulos normais, não em processos. [A]
6. Coloque componentes independentes em ramos paralelos da árvore de supervisão (no Phoenix, Endpoint e Repo), para que a falha de um não derrube o outro. [A]
7. Microsserviços HTTP+JSON são RPC renomeado; não é novidade. [A] Antes de quebrar o monolito em serviços de rede, veja se processos supervisionados dentro de uma VM resolvem. [D]
8. Para aprender uma linguagem a fundo: documentação oficial inteira, um livro completo, screencasts, um segundo livro, exercícios, e escrever sobre o que aprendeu quase todo dia. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Elixir é a melhor escolha entre as linguagens novas de alta concorrência | Concorrência + confiabilidade (OTP) | 2015, um mês de estudo | Opinião; Elixir segue forte em tempo real [C] |
| Alta concorrência sozinha não basta, precisa de confiabilidade | Supervisão | 2015 | Sim |
| Elixir é camada fina e moderna sobre Erlang, inspirada em Ruby, mas não um port | Sintaxe | 2015 | Sim |
| Dev médio levaria 3–4 meses para o mesmo material | Ele estudou focado | 2015 | Estimativa pessoal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Phoenix | Framework web Elixir | Web, APIs, tempo real | — | BEAM | Atual (LiveView) [C] |
| Ecto Repo | Acesso a banco como processo com pool | Toda app com banco | — | BEAM | Atual |
| Phoenix PubSub | Mensagens entre processos/nodes | Canais, broadcast | — | BEAM | Atual |
| Floki | Parse de HTML | Scraping | — | Elixir | Atual |
| Poolboy | Pool de processos | Recursos limitados | — | BEAM | Mantido [C] |
| Elixir Sips, Programming Elixir, Little Elixir & OTP Guidebook | Estudo | Iniciantes | — | — | Elixir Sips encerrado; livros com edições novas [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser "separar pagamentos, autenticação e analytics em microsserviços", ele lembraria que isso é RPC e, em Elixir, consideraria processos supervisionados na mesma aplicação antes. [D]
- Se o PM perguntar o que acontece se o banco cair, ele mostraria que o Repo reinicia sem derrubar o servidor web. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a regra "recurso externo → GenServer supervisionado; lógica pura → módulo" é a recomendação da comunidade até hoje.
- **Concordo em parte:** "processo = serviço" pode levar a criar GenServer demais; processos são para estado, concorrência e isolamento de falhas, não para organizar código. [C]
- **Discordo / alternativa:** a comunidade Elixir alerta contra usar GenServer como gargalo único (um processo serializa todas as chamadas); para leitura concorrente, use ETS. [C]

## Correções
| No original | Correto |
|---|---|
| "caixa de mensagens (mais corretamente chamada de run-queue)" | Mailbox é a fila de mensagens do processo; run-queue é a fila de processos prontos de cada scheduler. São coisas diferentes [C] |
| Coletor de lixo "copy collector geracional, de 2 estágios" | É geracional com cópia (duas gerações); descrição aproximada, ok [C] |

## Termos explicados para o PM
- **Microsserviço:** pedaço do sistema rodando separado e conversando por rede (geralmente HTTP).
- **RPC:** chamar uma função que roda em outra máquina como se fosse local.
- **Scheduler (BEAM):** gerente interno que reparte o tempo de CPU entre os processos leves; um por núcleo.
- **Repo (Ecto):** o "serviço" de banco de dados de uma app Phoenix.

## Ligações
- Observando Processos em Elixir: https://akitaonrails.com/2015/11/22/observando-processos-em-elixir-the-little-elixir-otp-guidebook/
- Exercício ExMessenger: https://akitaonrails.com/2015/11/25/exercicio-exmessenger-entendendo-nodes-em-elixir/
- O Obrigatório "Por Que Elixir?": https://akitaonrails.com/2015/12/01/o-obrigatorio-por-que-elixir-visao-pessoal/
- Melhorando a Performance de Integração entre Microservices com Memcache e ETAGs: https://akitaonrails.com/2016/03/23/melhorando-performance-integracao-microservices-memcache-etags/
