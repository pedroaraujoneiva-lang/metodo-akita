# Ruby Symbols

- **Fonte:** https://akitaonrails.com/2007/11/26/ruby-symbols/ (tradução do artigo no RubyLearning)
- **Data:** 26/11/2007 · **Tipo:** tutorial
- **Situação em 2026:** Atual · símbolos seguem sendo o jeito idiomático de nomear identificadores em Ruby; o argumento de memória mudou um pouco (literais de string congelados, GC de símbolos desde Ruby 2.2).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Símbolos (`:nome`) são identificadores únicos em memória, legíveis como strings e econômicos como constantes; use-os como nomes e chaves, e strings para texto.

## Quando a LLM deve consultar este cartão
- Escrever ou revisar código Ruby/Rails com hashes e opções.
- Bugs de "chave não encontrada" por misturar `"id"` e `:id`.

## Regras práticas
1. Use símbolo para identificadores (nomes de atributos, chaves de hash, opções); use string para texto que muda ou vem do usuário. [A base · D regra]
2. Cada literal `"texto"` cria um objeto novo; o mesmo `:simbolo` é sempre o mesmo objeto. [A] (com `# frozen_string_literal: true`, literais iguais podem ser compartilhados [C])
3. Dados de formulário chegam como strings; converta chaves quando precisar (`to_sym`, `symbolize_keys`). No Rails, `params` aceita as duas formas. [A, com ressalva C]
4. Converta com `"a".to_sym` e `:a.to_s`. [A]
5. Não converta entrada arbitrária do usuário em símbolo em Ruby antigo (< 2.2): símbolos não eram coletados e isso podia esgotar memória. [C]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Símbolo = eficiente como constante, bonito como string | Não precisa pré-declarar | 2007 | Sim |
| Constantes para cada nome deixam o código feio | Menos legível | 2007 | Sim, para identificadores |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby Symbol | Identificadores | Chaves, nomes | Texto variável | Qualquer | Atual |
| ActiveSupport (`symbolize_keys!`, `HashWithIndifferentAccess`) | Lidar com chaves string/símbolo | Rails | — | Qualquer | Atual |

## Receitas e comandos
```ruby
"a".object_id == "a".object_id   # false (objetos diferentes)
:a.object_id == :a.object_id     # true
{ id: 1 }[:id]                   # sintaxe moderna de hash (Ruby 1.9+) [C]
```

## Como o Akita decidiria (heurísticas)
- Em Ruby, chaves de hash internas do código são símbolos, salvo motivo. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** uso idiomático.
- **Concordo em parte:** o argumento de memória perdeu peso com strings congeladas; a razão principal hoje é semântica e convenção.
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| Código formatado com quebras perdidas (`belongs_to :category belongs_to :account`, constantes coladas) | Cada chamada em linha própria [C] |
| "tuod" | tudo [C] |

## Termos explicados para o PM
- **Símbolo:** um "nome" fixo e único que o Ruby guarda uma vez só.
- **Hash:** tabela de chave → valor.

## Ligações
- "Anatomia de Ruby Blocks/Closures" (série RubyLearning, mesmo lote).
