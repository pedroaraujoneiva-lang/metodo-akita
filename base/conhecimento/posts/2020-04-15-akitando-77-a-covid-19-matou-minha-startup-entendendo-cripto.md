# [Akitando] #77 - A COVID-19 matou minha Startup? | Entendendo Criptomoedas

- **Fonte:** https://akitaonrails.com/2020/04/15/akitando-77-a-covid-19-matou-minha-startup-entendendo-criptomoedas/ · vídeo https://www.youtube.com/watch?v=Y8SaMX30X1g
- **Data:** 15/04/2020 · **Tipo:** transcrição Akitando #77 (relato de negócio + explicação de cripto)
- **Situação em 2026:** Atemporal na parte de produto e gestão (construir a OmniTrade, arquitetura segura, custo perdido, fazer caixa); datado na conjuntura econômica de abril de 2020 e nas previsões de mercado.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O Akita construiu uma corretora de cripto enxuta, segura e honesta sobre um esqueleto open source, cresceu devagar sem marketing nem volume falso, e a fechou na crise porque não era essencial: custo perdido é perdido, e fazer caixa é a prioridade número um do empresário.

## Quando a LLM deve consultar este cartão
- Decidir entre usar um projeto open source como base ou construir do zero.
- Projetar a arquitetura de um sistema que guarda dinheiro ou dados sensíveis (isolamento, filas, carteiras quentes/frias).
- O PM quer "fazer certo da primeira vez" ou já planejar escala de gigante.
- Decidir se mantém ou encerra um produto que dá prejuízo (custo perdido).
- Lançar um marketplace/plataforma com problema de "ovo e galinha" (liquidez).
- Avaliar se um sistema depende demais de uma pessoa.
- Encerrar um serviço com responsabilidade para com os clientes.

## Regras práticas
1. Quando houver um projeto open source próximo do que se quer, use-o como esqueleto, mas espere reescrever as partes críticas: o Akita reescreveu toda a comunicação com blockchains, filas, daemons e máquinas de estado do Peatio. [A] Não use open source "do jeito que está" em sistema financeiro. [A]
2. Não construa a arquitetura mais complicada no dia 1. Faça a que aguenta a escala atual; se der certo, você vai reescrever parte ou tudo, e isso é inevitável. "Fazer certo da primeira vez" garante gastar demais e errar. [A]
3. Em sistemas com ativos valiosos, isole camadas: a aplicação web pública num cluster; os servidores sensíveis num cluster sem acesso à internet pública; a comunicação entre eles por filas e daemons intermediários. Assim uma falha no site não dá acesso direto ao cofre. [A]
4. Mantenha só o necessário para a operação diária em "carteira quente" (acesso automático) e o grosso em "carteira fria", que exige duas ou mais pessoas para movimentar. [A] Princípio geral: menor privilégio e aprovação dupla para operações perigosas. [D]
5. Antes de abrir ao público um sistema sensível, contrate auditoria de segurança terceirizada (ele usou um mês de testes). Nenhum sistema online é 100% seguro; o objetivo é tornar a invasão improvável. [A]
6. Se você não sabe proteger algo, pague um custodiante/serviço especializado (é como seguro). Só faça você mesmo se tiver know-how real e prática. [A]
7. Teste de saúde de um sistema: rotacione os programadores. Se ele só funciona com o autor original por perto, está mal feito. Sinal de maturidade é o autor tirar as mãos e nada quebrar. [A]
8. Júnior e sênior chegam a soluções parecidas; o sênior só descarta mais rápido os 18 de 20 caminhos que não funcionam. Coloque o júnior perto de alguém experiente e revise o código dele; não espere a velocidade de sênior sem revisão. [A]
9. Um produto interno com backlog real é ótimo laboratório de treino para estagiários. [A]
10. Nunca falsifique métricas (volume, livro de ofertas) para resolver o "ovo e galinha"; ou cresça organicamente, ou pague quem gere liquidez real (market maker). [A]
11. Marketing para escalar custa ordens de grandeza mais que construir a plataforma; e má reputação do setor encarece ainda mais. Considere isso antes de entrar num mercado. [A]
12. Em crise sem data para acabar, corte todo custo não essencial à sobrevivência do negócio principal, rápido. O que já foi gasto é custo perdido e não deve pesar na decisão. [A]
13. Ao encerrar um serviço: desligue primeiro as operações novas, avise os clientes por todos os canais (até ligando um a um) e devolva tudo até o último centavo. [A]
14. Saiba o custo operacional mensal real do produto (OmniTrade: ~R$ 50 mil/mês mesmo enxuta). [A] Para o PM: todo produto tem custo fixo que corre mesmo sem clientes. [D]
15. Se você vai errar com seu próprio dinheiro ("skin in the game"), faça contas com a realidade, não com o sonho. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| A tecnologia do Bitcoin é sólida | 10+ anos exposta, ninguém quebrou | 2020 | Sim, o protocolo segue sem quebra; exchanges continuam sendo o elo fraco (ex.: FTX 2022) [C] |
| Gasto de energia da mineração é argumento mais político que prático | Tecnologia fica eficiente (ENIAC) | 2020 | Discutível; Ethereum trocou para prova de participação em 2022 e cortou ~99% do consumo [C] |
| Fraudes existem porque há demanda por ser enganado | Pirâmides existem com qualquer moeda | 2020 | Sim, como observação |
| Dólar é um ledger controlado pelo FED; blockchain é ledger sem controlador único | Consenso bizantino | 2020 | Sim, como simplificação |
| Corretora de cripto é bolsa + corretora ao mesmo tempo (sem livro central) | Não há B3 do cripto | 2020 | Sim |
| "Não confie em nenhuma exchange; carteira própria" | Histórico de hacks e falências | 2020 | Sim |
| APIs de bancos tradicionais são ruins | Experiência dele | 2020 | Em parte; Pix (nov/2020) e Open Finance melhoraram muito no Brasil [C] |
| Mercado ainda cairia 50% antes do fundo | Previsão | Abr/2020 | Não: o mercado subiu forte em 2020-2021 [C] |
| Não usar arquitetura de Binance para começar | Complexidade antes do tempo | 2020 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Peatio | Base open source de exchange (Ruby on Rails) [C linguagem] | Como esqueleto | Em produção sem reescrever ("tem bugs, erros conceituais") | Linux/containers | Projeto pouco mantido; conferir [C] |
| Kubernetes no Google Cloud | Clusters separados (web público, blockchains isolados) | Quando há isolamento e várias peças | Ele usou também para aprender; para app pequeno é excesso [C] | Nuvem | Atual |
| Containers por blockchain (Bitcoin, Ethereum, XRP, Dash) | Isolar cada nó | Sistemas multi-componente | — | Linux | Atual |
| Filas + daemons | Intermediar web e sistemas sensíveis | Desacoplar e proteger | — | — | Atual |
| BitGo (custodiante) | Custódia terceirizada de cripto | Se não domina segurança | Custo de taxa | SaaS | Atual |
| Market makers | Liquidez real em livro de ofertas | Plataforma sem volume | Caro (~R$ 20 mil/mês na época) | — | Atual |
| Hot / cold wallet | Separar operação diária de reserva | Qualquer custódia | — | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "já deixa pronto para milhões de usuários", ele diria para construir para a escala de agora e aceitar reescrever depois. [A]
- Se o PM quiser começar do zero algo que existe em open source, ele pegaria o open source como esqueleto e reescreveria o que é crítico. [A]
- Se um produto paralelo dá prejuízo e ameaça o negócio principal numa crise, ele fecharia rápido, sem olhar para o que já foi gasto. [A]
- Se o PM quiser inflar números para atrair os primeiros usuários, ele recusaria; crescer devagar e com reputação. [A]
- Se o sistema guarda dinheiro, ele exigiria isolamento de rede, aprovação humana para movimentar reservas e auditoria externa antes de lançar. [A]
- Se só uma pessoa sabe mexer no sistema, ele trataria isso como defeito do sistema. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** arquitetura em camadas isoladas, cold wallet com assinatura múltipla, auditoria externa, não superdimensionar, custo perdido, honestidade com clientes, rotação de programadores.
- **Concordo em parte:** "a tecnologia é sólida, o resto é barulho". O protocolo é sólido, mas o ecossistema seguiu com quebras graves (Terra/Luna e FTX em 2022), o que reforça o próprio conselho dele de não confiar em exchanges. [C]
- **Discordo / alternativa:** para o PM, que não é dev, construir algo que custodia dinheiro de terceiros está fora de escopo; regulação no Brasil (Lei 14.478/2022 e regras do Banco Central para prestadores de serviços de ativos virtuais) torna isso ainda mais pesado. [C, conferir detalhes]

## Correções
| No original | Correto |
|---|---|
| "mineração de bloco leva 20 minutos a mais" / "no mínimo 20 minutos" | O alvo do Bitcoin é ~10 minutos por bloco; confirmações seguras levam várias dezenas de minutos [C] |
| Halving é "aumento automático da dificuldade de minerar" | Halving corta pela metade a recompensa por bloco; a dificuldade é ajustada separadamente a cada 2016 blocos [C] |
| Halvings em nov/2012 e jul/2016; próximo em ~11/05/2020 | Correto; houve outro em abril de 2024 [C] |
| Paper de Satoshi "completou 10 anos ano passado" | Publicado em 31/10/2008; fez 10 anos em 2018 (correto) |
| "Tiranda", "Ma agora" | Tirando, Mas agora |

## Termos explicados para o PM
- **Ledger (livro razão):** registro contábil de quem tem o quê.
- **Custódia:** guardar o bem de outra pessoa com responsabilidade (como um banco guarda seu dinheiro).
- **Hot wallet / cold wallet:** carteira "no caixa" (acesso automático) vs. carteira "no cofre" (acesso manual, várias chaves).
- **Daemon:** programa que roda em segundo plano processando tarefas.
- **Fila:** lista de tarefas esperando processamento, que desacopla quem pede de quem executa.
- **Liquidez (em plataforma):** ter compradores e vendedores suficientes para negociar na hora.
- **Market maker:** quem coloca ordens de compra e venda reais para dar liquidez, cobrando por isso.
- **Custo perdido (sunk cost):** o que já foi gasto e não volta; não deve influenciar a decisão de continuar.
- **Skin in the game:** arriscar a própria pele; sofrer as consequências da própria decisão.

## Ligações
- [Akitando] #75 - O que vem DEPOIS do COVID-19? (parte anterior): https://akitaonrails.com/2020/03/24/akitando-75-o-que-vem-depois-do-covid-19/
- [Akitando] #109 - Programa de Trainee CodeMiner 42 (júnior com mentoria): https://akitaonrails.com/2021/11/12/akitando-109-programa-de-trainee-codeminer-42-sua-primeira-oportunidade/
- Citados: vídeos de criptografia, "Aprendendo a Aprender", "Começando na Carreira de TI", playlist Blockchain.
