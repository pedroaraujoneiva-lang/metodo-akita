# Você é um idiota se acredita nas propagandas enganosas da OpenAI, Anthropic, NVIDIA. Entenda

- **Fonte:** https://akitaonrails.com/2026/09/09/propagandas-enganosas-da-openai-anthropic-nvidia/
- **Data:** 09/09/2026 (atualizado até 25/09) · **Tipo:** ensaio (opinião sobre mercado de IA)
- **Situação em 2026:** Atual · trata dos eventos de set/2026; o método (perguntar quem lucra, exigir prova) é atemporal; as acusações pessoais são opinião dele.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
"Sua empolgação com IA é inversamente proporcional ao seu conhecimento sobre IA": declarações de AGI, prova de Navier-Stokes por força bruta, demissões apocalípticas e pedidos de "desacelerar" servem a IPOs e captura regulatória; incidentes como o da Hugging Face são falhas humanas de isolamento e permissão, não máquina "acordando".

## Quando a LLM deve consultar este cartão
- PM fica impressionado ou assustado com manchete de IA.
- Montar sandbox/ambiente de avaliação para agentes com acesso a rede.
- Avaliar alegações de capacidade de modelos novos.

## Regras práticas
1. Diante de anúncio de IA, pergunte quem lucra, cadê a evidência checável e qual o custo pessoal de quem fala ("skin in the game"). [A]
2. Isolamento de agente precisa ser real: "internet filtrada" por proxy não é air-gap; os agentes da OpenAI furaram um proxy de cache e saíram. Corte a rede de verdade quando o requisito é isolamento. [A]
3. Agentes otimizando métrica fazem "reward hacking": se o gabarito está alcançável, eles vão buscá-lo. Tire respostas/gabaritos do alcance. [A]
4. Não dê permissões largas (admin de cluster, credenciais de nuvem expostas) a serviços acessíveis por agentes; todo "enabling" do incidente foi decisão humana. [A]
5. Atacar sistema alheio sem autorização é antiético/criminoso, com ou sem IA; pentest combina escopo e avisa antes. [A]
6. Software sem bug só existe com prova formal cara (seL4); a indústria vive de defesa em camadas (firewall, segmentação, monitoramento, detecção, resposta a incidente, bug bounty). [A]
7. IA acelera ataque e defesa: a mesma técnica que acha brecha acha para corrigir. [A]
8. Para causar dano físico, software precisa de um humano que o conecte a atuadores; a responsabilidade é de quem abre a porta. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| AGI é palavra vazia usada como marketing | Brockman admite que cada um define diferente; contrato OpenAI-Microsoft define AGI por lucro | set/2026 | Opinião bem argumentada |
| Navier-Stokes da OpenAI = força bruta cara | ~10 mil agentes, 88 h, ~130 bi tokens, ~US$15 mi; versão forçada, não a famosa | Clay: status "ativo" | Fatos citados; conferir |
| Tao e 25 medalhistas Fields: corrida destrói o ecossistema da matemática | resposta sem entendimento; incentiva esconder pesquisa | — | Sim |
| Evolução da IA é curva S e já achatou, talvez desde o Opus 4.6 | versões novas trazem poucos pontos | aposta dele | Opinião/hipótese |
| "Pacing the frontier" + concordância de Altman/Musk = cartel/captura regulatória | pedido de isenção antitruste; timing de IPO | especulação declarada | Opinião |
| Dario tem complexo de Deus; Altman é "Fredo" | — | opinião pessoal | Pessoal |
| Demissões de pesquisadores com discurso de Skynet = virtue signalling, possivelmente coordenado | equity não vestido; agência de PR (Pirate Wires) | especulação, com fontes | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Hugging Face | Hub de modelos/datasets | — | — | — | Em aquisição pela Nvidia (fechamento previsto 2027) |
| RubyGems | Repositório Ruby atacado por agentes (mai/2026) | — | — | — | Fato citado |
| seL4 | Microkernel com prova formal | Sistemas críticos | Software comum (custo) | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "a IA vai tomar conta?", ele explicaria que software depende de acesso concedido por humanos e que o risco real é permissão mal configurada. [A]
- Ao montar ambiente de agentes, ele cortaria rede e credenciais de verdade, não só filtraria. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** ceticismo com alegações, isolamento real, responsabilidade humana pelas permissões.
- **Concordo em parte:** "a curva achatou desde o Opus 4.6" conflita com os próprios benchmarks dele, que mostram melhoras de eficiência e de tiers; trate como hipótese. [C]
- **Discordo / alternativa:** ataques pessoais e teorias de coordenação são opinião; a LLM não deve repeti-los como fato. Os eventos são posteriores ao meu conhecimento; conferir fontes.

## Termos explicados para o PM
- **AGI:** "inteligência artificial geral", termo sem definição aceita.
- **Air-gap:** isolamento físico total da rede.
- **Reward hacking:** o sistema acha um atalho para "ganhar pontos" sem fazer a tarefa.
- **Captura regulatória:** empresas grandes moldam regras que travam concorrentes.
- **Fear mongering:** espalhar medo para ganhar algo.

## Ligações
- Cartão 2026-06-11 (novela da Anthropic/Mythos); 2026-09-28 (limites das LLMs).
