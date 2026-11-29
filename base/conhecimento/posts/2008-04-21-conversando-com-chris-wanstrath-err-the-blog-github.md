# Conversando com Chris Wanstrath (Err the Blog/Github)

- **Fonte:** https://akitaonrails.com/2008/04/21/conversando-com-chris-wanstrath-err-the-blog-github/
- **Data:** 21/04/2008 · **Tipo:** entrevista (Chris Wanstrath, cofundador do GitHub)
- **Situação em 2026:** Atemporal · as lições de escala (o gargalo é SQL e código da aplicação, não o framework; otimização prematura; terceirizar operação) seguem válidas; os plugins e servidores citados envelheceram.
- **Marcação:** [A] o Akita diz · [W] Chris Wanstrath diz (o Akita pergunta e concorda em pontos marcados) · [D] deduzido · [C] complemento seu

## Em uma frase
Escalar Rails é a parte fácil; o difícil é SQL, processos em background e serviços de sistema. Otimize com dados reais, não antes, e terceirize a operação para se concentrar no produto.

## Quando a LLM deve consultar este cartão
- App Rails (ou outro ORM) ficando lento com muitos dados.
- Decidir se abandona o ORM por desempenho.
- Escolher hospedagem gerenciada versus cuidar da infraestrutura.
- Pensar em cache (memcached), jobs em background, webhooks.

## Regras práticas
1. Antes de culpar o framework/ORM, olhe o SQL e o código da aplicação: callbacks que buscam/salvam registros demais e gravações de linha inteira. [W; A concorda]
2. Grave só as colunas alteradas (atualização parcial) em tabelas grandes com muitos índices. [W] Já é padrão no Rails desde 2.1. [C]
3. Só abandone o ORM se perder controle sobre o SQL gerado; para um caminho crítico simples (ex.: autenticar a cada push), um script leve sem carregar o framework inteiro é legítimo. [W]
4. Não faça otimização prematura; no Chowhound eles otimizaram cedo demais e pouco o que importava. [W]
5. Escalabilidade só se aprende com carga real; estude como sites grandes fazem (replicação, sharding, memcached). [W]
6. Terceirize a operação para especialistas quando o time é pequeno; a melhor situação é não precisar escolher servidor de aplicação. [W]
7. Distribua extensões/plugins como gems: versionamento e distribuição já resolvidos. [W]
8. Se não há tempo para fazer algo, faça esse algo demorar menos (automatize o fluxo). [W]
9. Decisões de produto devem seguir dados (testes A/B), não hierarquia. [W]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| GitHub é o "killer app" do Rails | Produto inovador sobre Git | 2008 | Sim (GitHub ainda roda Rails) [C] |
| Concorda que o gargalo raramente é o ActiveRecord | Experiência própria | 2008 | Sim |
| Fluxo dele com Git resumido em 4 tarefas Sake | Simplificar linha de comando | 2008 | Hoje aliases do Git bastam [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| memcached / cache_fu | Cache de objetos e fragmentos | Leituras repetidas caras | — | Linux | memcached atual; cache_fu obsoleto (Rails.cache nativo; Solid Cache) [C] |
| Sequel | Acesso a banco leve em Ruby | Scripts rápidos, alternativa ao AR | — | Ruby | Atual |
| will_paginate | Paginação | — | Hoje Pagy/Kaminari [C] | Ruby | Datado |
| Webhooks (post-receive) | Notificar outros sistemas via POST JSON | Integrações | — | — | Atual, padrão |
| Engine Yard | Hospedagem gerenciada Rails | — | — | — | Datado [C] |
| Mongrel, Thin, Ebb, Passenger | Servidores de app Ruby | — | Hoje Puma (+ Thruster) [C] | Linux | Obsoletos exceto Passenger |
| God | Monitorar processos | — | Hoje systemd [C] | Linux | Obsoleto |
| Sake | Tarefas rake portáteis | — | — | Ruby | Obsoleto |

## Como o Akita decidiria (heurísticas)
- Se o app ficar lento, ele (com Chris) mediria e olharia o SQL antes de trocar de tecnologia. [A/D]
- Se o time for pequeno, preferiria hospedagem gerenciada para focar no produto. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** gargalo no SQL; não otimizar antes de ter carga real.
- **Concordo em parte:** "terceirize tudo" — o próprio DHH/37signals saiu da nuvem em 2023 por custo; vale para times pequenos, reavalie com escala. [C]

## Termos explicados para o PM
- **ORM / ActiveRecord:** tradutor entre código e banco de dados.
- **Sharding:** dividir um banco grande em vários pedaços.
- **Webhook:** um sistema avisa outro automaticamente quando algo acontece (ex.: "novo push").
- **Teste A/B:** mostrar duas versões a grupos diferentes e medir qual funciona melhor.

## Ligações
- Micro Tutorial de Git — https://akitaonrails.com/2008/04/02/micro-tutorial-de-git/
- Conversando com Joshua Peek — https://akitaonrails.com/2008/09/27/conversando-com-joshua-peek/
