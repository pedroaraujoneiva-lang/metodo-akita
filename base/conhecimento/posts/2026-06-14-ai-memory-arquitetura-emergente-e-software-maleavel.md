# ai-memory: arquitetura emergente e software maleável

- **Fonte:** https://akitaonrails.com/2026/06/14/ai-memory-arquitetura-emergente-e-software-maleavel/
- **Data:** 14/06/2026 · **Tipo:** ensaio (estudo de caso de projeto)
- **Situação em 2026:** Atemporal · o princípio (arquitetura emerge do uso; abstrair depois) não envelhece; os números do projeto são de jun/2026.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Software bom é cultivado como argila, não montado como Lego: comece com "um só de tudo", deixe o uso puxar as funcionalidades, conviva com duplicação e só extraia abstrações quando o padrão ficar óbvio.

## Quando a LLM deve consultar este cartão
- PM pede para "planejar a arquitetura completa antes de começar".
- Tentação de criar camadas, permissões, multiusuário ou suporte a vários sistemas antes de haver usuários.
- Decidir quando é hora de refatorar código duplicado.
- Projeto aberto começando a receber contribuições.

## Regras práticas
1. Comece com um MVP de "um só de tudo": um usuário, uma máquina, um workspace, um sistema operacional. [A]
2. Não desenhe abstração para problema que ainda não existe (permissão elaborada sem usuários etc.): vira camisa de força e quase sempre está errada. [A]
3. Siga "make it work, make it right, make it fast" (Kent Beck), nessa ordem. [A]
4. Aceite duplicação e código "meia-boca" temporários enquanto as funcionalidades chegam; refatore quando o padrão repetido estiver claro e o software já estiver em uso. [A]
5. Extraia a abstração do código que já existe (ex.: `ScopeResolver` central substituiu ~30 linhas duplicadas em vários handlers), não invente antes. [A]
6. Ao refatorar, centralize regras sensíveis (permissão, escopo, consistência) numa autoridade única, e endureça as fronteiras (ex.: "prevent scoped fallback bleed"). [A]
7. Nunca reescreva do zero para encaixar numa estrutura pré-concebida; evolua. [A]
8. Depois de maduro, escreva padrões e regras para código novo, baseados no código real. [A]
9. KISS é não resolver problema que você não tem, não é escrever pouco código. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Falácia do Lego": planejar tudo antes apodrece rápido | adivinhar o futuro erra; estrutura cristalizada cedo vira prisão | — | Sim |
| Software nunca está pronto | escultura de barro sempre úmida; Agile original | recorrente | Sim |
| Multiusuário "emergiu" | ninguém planejou; veio de PRs de quem precisou | ai-memory | Sim |
| Abrir o código acelera | 26 pessoas, 482 commits, 59 PRs mergeados em 24 dias; Windows/macOS vieram de terceiros | jun/2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ai-memory | Memória de longo prazo compartilhada entre agentes (wiki em git, busca FTS, handoff, consolidação via LLM) | Projetos com agentes de código | — | Linux, macOS, Windows; local/self-hosted | Atual (ver 2026-07-20 e 2026-09-02) |
| Rust (workspace de 10 crates) | Linguagem do ai-memory | — | — | — | Atual |
| MCP (Model Context Protocol) | Ligar ferramentas aos agentes | Expor memória ao agente | — | — | Atual |
| Hooks dos agentes | Capturar eventos da sessão | Captura automática | — | — | Atual |

## Receitas e comandos
- Padrão de refatoração: transformar lógica repetida em cada handler em um objeto resolvedor criado uma vez (`scope_resolver()`) e chamado com uma linha em cada handler. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "já deixa pronto para multiusuário/Windows/escala", ele faria a versão de um usuário primeiro e acrescentaria quando houver demanda real. [A]
- Se o código tiver a mesma lógica em 3+ lugares e o produto já estiver em uso, é hora de centralizar. [A]
- Se a pergunta for "quando a arquitetura fica pronta?", a resposta é nunca: ela evolui com o uso. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** totalmente; é o mesmo "primeiro o mais simples que funciona" do METODO-AKITA.
- **Concordo em parte:** algumas decisões são caras de mudar depois (formato de dados persistidos, segurança/autenticação, contrato de API pública). Para essas, vale pensar um pouco mais no início. [C]
- **Discordo / alternativa:** nada.

## Termos explicados para o PM
- **MVP:** produto mínimo viável, a menor versão que já resolve algo.
- **Refatorar:** reorganizar o código sem mudar o que ele faz.
- **Crate:** pacote/módulo em Rust.
- **Handler:** função que atende um tipo de pedido.
- **FTS (full-text search):** busca por palavras dentro de textos.
- **Handoff:** passar o contexto de um agente para outro.

## Ligações
- Post original do ai-memory: https://akitaonrails.com/2026/05/23/criei-sistema-memoria-agentes-codigo-ai-memory/
- Software nunca está pronto: https://akitaonrails.com/2026/03/01/software-nunca-esta-pronto-4-projetos-a-vida-pos-deploy-e-por-que-one-shot-prompt-e-mito/
