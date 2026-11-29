# Rails Manifesto

- **Fonte:** https://akitaonrails.com/2006/04/11/rails-manifesto/
- **Data:** 11/04/2006 · **Tipo:** ensaio
- **Situação em 2026:** Histórico · os princípios DRY e convenção sobre configuração seguem vivos; a briga com J2EE/EJB acabou há muito.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Aplicação web deveria ser simples; Rails acerta onde o J2EE errou, com dois princípios: não se repetir (DRY) e preferir convenções a configuração.

## Quando a LLM deve consultar este cartão
- Explicar ao PM por que escolher um framework "opinativo" (Rails, Django, Laravel) para um app web comum.
- Decidir entre configurar tudo na mão ou seguir as convenções da ferramenta.
- Responder a objeções do tipo "linguagem X é lenta / não escala".

## Regras práticas
1. Quando a ferramenta oferece uma convenção (nome de arquivo, pasta, tabela), siga-a em vez de configurar; menos arquivo de configuração é menos erro. [A]
2. Quando aparecer copiar-e-colar, extraia em helper, template ou componente (DRY). [A]
3. Quando o requisito mudar, a plataforma deve tornar a mudança barata; desconfie de processos e diagramas (UML) que encarecem mudança. [A] Não vale para documentar sistemas críticos com exigência regulatória. [C]
4. Antes de rejeitar uma tecnologia nova por preconceito ("é interpretada, então é lenta"), troque os nomes: os mesmos argumentos foram usados contra Java 10 anos antes. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| A Sun errou com J2EE | Tentou resolver 100% dos casos "enterprise" e complicou o simples | 2006, EJB 1/2 | Histórico; Java moderno (Spring Boot) já é bem mais enxuto [C] |
| UML serve para consultorias cobrarem mais | Engessa mudanças | 2006, auge da UML | Exagero retórico; diagramas leves ainda ajudam [C] |
| Rails é a primeira plataforma realmente ágil | Torna mudança barata | 2006 | A ideia (framework produtivo + convenções) virou padrão da indústria [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby on Rails | Framework web MVC | App web CRUD, produto que muda rápido | Sistemas de tempo real pesado [C] | Linux/macOS; Windows via WSL [C] | Atual (Rails 8) [C] |
| J2EE/EJB 1-2 | Plataforma "enterprise" Java | Nunca em projeto novo | Sempre | JVM | Obsoleto |
| UML | Diagramas de modelagem | Comunicação pontual | Como contrato rígido | — | Datado |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um app web de cadastro comum, ele tenderia a um framework de convenções (Rails) em vez de montar peças avulsas, porque o trivial (persistência, MVC, cache, segurança) já vem pronto. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** DRY e convenção sobre configuração continuam ótimos critérios.
- **Concordo em parte:** "Web deveria ser simples" — o front-end moderno (SPA) complicou muito; o próprio Rails voltou a defender HTML no servidor (Hotwire). [C]
- **Discordo / alternativa:** DRY levado ao extremo gera abstrações prematuras; a regra "três repetições antes de abstrair" é um bom contrapeso. [C]

## Termos explicados para o PM
- **DRY:** "não se repita"; cada conhecimento fica num lugar só, como uma planilha com uma única célula de preço em vez de dez cópias.
- **Convenção sobre configuração:** se você põe o arquivo no lugar e com o nome esperados, a ferramenta acha sozinha, sem precisar de manual de instruções.
- **J2EE/EJB:** a plataforma corporativa de Java dos anos 2000, famosa pela burocracia.

## Ligações
- David Hansson e Opinionated Software — https://akitaonrails.com/2006/12/05/david-hansson-e-opinionated-software/
