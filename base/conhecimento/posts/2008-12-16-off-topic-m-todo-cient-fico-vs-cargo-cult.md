# Off-Topic: Método Científico vs Cargo Cult

- **Fonte:** https://akitaonrails.com/2008/12/16/off-topic-m-todo-cient-fico-vs-cargo-cult/
- **Data:** 16/12/2008 · **Tipo:** ensaio
- **Situação em 2026:** Atemporal · experimentar antes de decidir e não aplicar receitas sem entender continua central (e vale em dobro para código gerado por LLM).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Antes de decidir, faça a pergunta certa, pesquise, formule hipóteses e teste com provas de conceito descartáveis; aplicar padrões e "boas práticas" sem saber por quê é cargo cult.

## Quando a LLM deve consultar este cartão
- Escolher tecnologia, arquitetura ou biblioteca nova.
- O PM acha que protótipo descartável é desperdício.
- Revisar código cheio de padrões, comentários e camadas sem motivo.
- Início de qualquer projeto novo.

## Regras práticas
1. Diante de uma dúvida técnica, siga mentalmente o método: pergunta → pesquisa rápida → hipótese → experimento → conclusão → comunicar. [A]
2. Antes de escolher tecnologia, faça provas de conceito fora do código do projeto, num ambiente separado, sabendo que vão para o lixo. [A]
3. Pergunte se a pergunta importa (como uma história no backlog): não gaste tempo respondendo pergunta irrelevante. [A]
4. Não use padrões, injeção de dependência ou comentários "porque deveria"; saiba a razão de cada estrutura. [A]
5. Toda crença técnica que você não consegue argumentar deve ser pesquisada; se não resiste a contra-argumentos, jogue fora. [A]
6. Se alguém provar que você está errado, agradeça: economizou seu tempo futuro. [A]
7. Ao entrar num projeto, assuma que você não sabe o que precisa ser feito; levante hipóteses e experimente antes. [A]
8. Dose o preparo: não gaste 15 dias de preparação num projeto de 20, mas faça o mínimo. [A]
9. Não confie em previsões de futuro ("Rails vai vingar?"); responda "não sei". [A]
10. Simplifique expressões óbvias: `return a == b` em vez de `if/else` devolvendo true/false. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Certificações são nocivas para quem não raciocina | Geram cargo cult | 2008 | Opinião recorrente dele |
| Mitos: "relacional é sempre o melhor", "estático é melhor", "OO é o ápice", "Rails não escala" | Ideias pré-concebidas | 2008 | Em parte: depois da onda NoSQL, o relacional (Postgres) voltou a ser a escolha padrão sensata [C] |
| 4 meses de protótipos evitaram 20 meses de projeto (YellowPages) | Due diligence é seguro | 2008 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| PHP `mysql_*` (contraexemplo) | Acesso a MySQL | Nunca | Sempre (removido no PHP 7) [C] | — | Obsoleto |
| Programação funcional | Alternativa a threads para concorrência | Concorrência | — | — | Atual |
| Bancos não relacionais | Alternativa ao relacional | Casos específicos | Como padrão sem motivo [C] | — | Atual, nicho |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir uma tecnologia nova "porque todo mundo usa", ele faria uma prova de conceito curta antes de adotar. [A/D]
- Se o PM reclamar de "código jogado fora", ele explicaria que protótipo é seguro contra meses de retrabalho. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** experimentação e ceticismo.
- **Concordo em parte:** na lista de mitos, ele mesmo cai em generalização ("burrice" de quem prefere tipagem estática); hoje tipos (TypeScript, Sorbet/RBS) são vistos como ganho de produtividade em times grandes. [C]

## Correções
| No original | Correto |
|---|---|
| O exemplo PHP não diz qual é o "problema gravíssimo" | Provavelmente: traz a tabela inteira e filtra no laço em vez de usar `WHERE` no SQL; também conecta como `root` com senha fixa no código. [D] |

## Termos explicados para o PM
- **Cargo cult:** imitar o ritual sem entender o mecanismo (tribos que construíam aviões de palha esperando carga).
- **Prova de conceito:** pedaço de código feito só para testar se uma ideia funciona, depois descartado.
- **Hipótese:** explicação provisória que precisa ser testada.
- **Due diligence:** investigação cuidadosa antes de uma decisão grande.

## Ligações
- A Falácia do Custo Perdido — https://akitaonrails.com/2007/08/19/a-falcia-do-custo-perdido/
- 100% pure Object-Oriented: The Fallacy — https://akitaonrails.com/2007/09/04/100-pure-object-oriented-the-fallacy/
- [Off-Topic] Procurar Raciocinar Faz Bem — https://akitaonrails.com/2009/09/26/off-topic-procurar-raciocionar-faz-bem/
