# Conversando com David Black

- **Fonte:** https://akitaonrails.com/2007/05/11/conversando-com-david-black/
- **Data:** 11/05/2007 · **Tipo:** entrevista
- **Situação em 2026:** Histórico · história da Ruby Central e do livro "Ruby for Rails"; a tese "para fazer Rails você precisa saber Ruby" continua válida.
- **Marcação:** [A] o Akita diz (ou o entrevistado, indicado) · [D] deduzido · [C] complemento seu

## Em uma frase
David Black insiste que desenvolver em Rails é escrever programas Ruby, então aprender Ruby de verdade (closures, objetos) é obrigatório; e o Akita critica a "fábrica de software" que fatia o trabalho do programador.

## Quando a LLM deve consultar este cartão
- PM perguntando se dá para "aprender só Rails".
- Discussão sobre times pequenos × fábricas de software.

## Regras práticas
1. Para trabalhar com Rails, aprenda Ruby (blocos, closures, objetos); copiar e colar trechos de outras apps não é desenvolver. [A, Black e Akita]
2. Uma pessoa ou time pequeno em Ruby entrega funcionalidade real rápido, mas o código precisa ser mantível por outras pessoas, não só pelo autor. [A, Black]
3. Não trate linguagens como torcida: gostar de uma não exige odiar dez. [A, Black]
4. Ruby não é "o próximo Smalltalk" nem "Python com end": avalie a linguagem pelo que ela é. [A, Black]

## Decisões e opiniões
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Não existe "começar só com Rails" sem Ruby [Black] | Rails é Ruby; confusão parecida com Perl × CGI | 2007 | Sim |
| Fábrica de software é ruim; software é como pintura com autor [Akita] | Complexidade dividida em papéis perde o todo | 2007 | Em parte (ver crítica) |
| Linguagem sozinha não muda cultura de desenvolvimento [Black] | Precisa de pessoas que queiram mudar | 2007 | Sim |
| Grandes empresas usam Rails para ferramentas internas [Black] | — | 2007 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby 1.8 / 1.9 | Linguagem | — | — | Unix/Linux | Ruby 3.x hoje [C] |
| JRuby, Rubinius | Implementações alternativas | — | — | JVM / — | JRuby ativo; Rubinius parado [C] |
| Livros: Programming Ruby (Pickaxe), The Ruby Way, Ruby for Rails | Aprender Ruby | Base da linguagem | — | — | Edições antigas; Pickaxe tem edição para Ruby 3.3 [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser formar alguém em Rails, comece pelo Ruby puro. [D]
- Prefira time pequeno e responsável pelo todo a linha de produção fatiada. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** aprender a linguagem antes do framework.
- **Concordo em parte:** a crítica à fábrica de software; em produtos grandes alguma divisão de papéis é inevitável, mas times pequenos com dono do todo seguem sendo o ideal do Akita.
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| "Rals" | Rails [C] |

## Termos explicados para o PM
- **Fábrica de software:** empresa que divide o desenvolvimento em etapas e papéis rígidos, como linha de montagem.
- **CGI:** jeito antigo de um servidor web rodar um programa para gerar a página.

## Ligações
- "Conversando com Chad Fowler", "Conversando com Hal Fulton" (mesmo lote).
