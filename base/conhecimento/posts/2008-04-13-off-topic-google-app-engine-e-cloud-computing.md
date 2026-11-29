# Off-Topic: Google App Engine e Cloud Computing

- **Fonte:** https://akitaonrails.com/2008/04/13/off-topic-google-app-engine-e-cloud-computing/
- **Data:** 13/04/2008 · **Tipo:** ensaio / análise
- **Situação em 2026:** Atual · o mapa de opções de hospedagem e a regra sobre aprisionamento ao fornecedor (lock-in) continuam corretos; os produtos citados mudaram (SimpleDB e App Engine original quase sumiram; Heroku hoje é pago).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
"Nuvem" é cobrança por uso de recursos elásticos; é barata e flexível no começo, mas amarra sua aplicação ao fornecedor. Quanto mais compromisso, mais barato no curto prazo e mais caro no longo.

## Quando a LLM deve consultar este cartão
- Escolher onde hospedar um app (servidor próprio, VPS, PaaS, nuvem).
- Comprar software, usar open source, desenvolver ou assinar SaaS.
- Decidir se usa serviços proprietários de nuvem (banco, storage, filas).
- Avaliar serviços gratuitos para dados importantes.

## Regras práticas
1. Para software, compare quatro caminhos: comprar comercial, usar open source (sem licença, mas com custo de administração, TCO), desenvolver sob medida (caro, resultado incerto) ou alugar como serviço (SaaS, menos customizável, TCO menor). [A]
2. Para hospedagem, conheça a escada: hosting próprio, co-location, shared hosting, VPS, nuvem elástica. Escolha pelo estágio e pelo orçamento. [A]
3. Em nuvem elástica, projete a aplicação para que qualquer servidor possa morrer: nada de dados importantes no disco local; guarde em storage/banco externos ("shared nothing"). [A]
4. Antes de usar serviços proprietários do fornecedor, aceite o custo de sair depois: lock-in é barato agora e caro no futuro; VPS/co-location é mais caro agora e mais fácil de migrar. [A]
5. Nunca guarde dados importantes só em serviço gratuito; tenha cópia e backup próprios (ele redireciona o Gmail para conta paga e mantém dois backups locais). [A]
6. Ao analisar um movimento de uma big tech, pense no modelo de negócio dela, não em altruísmo. [A]
7. Decida por análise de custo-benefício, que não é receita de bolo. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Cloud computing é termo de marketing para algo antigo (ASP) com preço granular | — | 2008 | Em parte; a nuvem virou muito mais que isso (serverless, gerenciados) [C] |
| App Engine é cópia da AWS e ameaça Heroku/Joyent | — | 2008 | Não se confirmou; AWS dominou [C] |
| Não hospede seu "Twitter" em serviço gratuito | Prejuízo é só seu | 2008 | Sim |
| Brigas de linguagem sobre App Engine (só Python) são fogo de palha | Empresas decidem o que querem | 2008 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| AWS EC2 / S3 | Servidores elásticos / armazenamento de objetos | Escala variável, arquivos | Projeto minúsculo (custo e complexidade) [C] | Nuvem | Atual |
| Amazon SimpleDB | Banco não relacional | — | Sempre (substituído por DynamoDB) [C] | Nuvem | Obsoleto |
| Google App Engine | PaaS do Google | — | — | Nuvem | Existe, nicho [C] |
| Heroku | PaaS para Rails | Protótipos, times sem ops | Custo alto em escala [C] | Nuvem | Atual, pago |
| VPS (Xen, VMware) | Máquina virtual alugada | Custo previsível, portabilidade | — | Linux | Atual (DigitalOcean, Hetzner) [C] |
| Shared hosting | Site simples barato | Freelancer, site estático | App sério | — | Datado |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "onde hospedo?", ele perguntaria quanto compromisso com o fornecedor a empresa aceita e pesaria custo agora × custo de sair depois. [A/D]
- Se o PM quiser guardar dados críticos num serviço grátis, ele diria não, ou exigiria backup próprio. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a regra do lock-in e dos backups; o desenho "servidor descartável" virou padrão (12-factor, contêineres).
- **Concordo em parte:** hoje há meio-termo com menos lock-in: contêineres (Docker) em VPS com ferramentas como Kamal, ou bancos gerenciados com protocolo padrão (Postgres). [C]

## Termos explicados para o PM
- **TCO:** custo total de ter algo: compra + manutenção + pessoas + tempo.
- **SaaS/ASP:** software alugado pela internet (ex.: Gmail, Salesforce).
- **VPS:** "apartamento" num prédio-servidor: compartilha o prédio, mas a porta é só sua.
- **Elástico:** liga mais servidores no pico e desliga depois, pagando pelo uso.
- **Lock-in:** ficar preso a um fornecedor porque sair é caro.

## Ligações
- Conversando com Avi Bryant - Parte 2 (share nothing vs share everything) — https://akitaonrails.com/2007/12/22/conversando-com-avi-bryant-parte-2/
- [Dica Rápida] Timeout no Heroku — https://akitaonrails.com/2014/01/31/dica-rapida-timeout-no-heroku/
