# Conversando com Evan Phoenix

- **Fonte:** https://akitaonrails.com/2008/02/11/conversando-com-evan-phoenix/
- **Data:** 11/02/2008 · **Tipo:** entrevista
- **Situação em 2026:** Histórico · o Rubinius perdeu relevância e está parado, mas várias ideias dele vingaram: ruby/spec, FFI, GC geracional, "Ruby em Ruby" e a multi-VM que lembra os Ractors.
- **Marcação:** [A] o Akita diz (ou o entrevistado, indicado) · [D] deduzido · [C] complemento seu

## Em uma frase
Evan Phoenix descreve o Rubinius: VM inspirada no Smalltalk-80, com a maior parte do Ruby escrita em Ruby, GC geracional, FFI para chamar C sem escrever wrapper, especificações em RSpec compartilhadas com JRuby/IronRuby e commit liberado para quem manda um bom patch.

## Quando a LLM deve consultar este cartão
- Chamar biblioteca C a partir de Ruby (FFI).
- Organizar um projeto open source (testes como porta de entrada, acesso de commit).
- Explicar threads verdes × nativas e trava global.

## Regras práticas
1. Para chamar uma função de biblioteca C em Ruby sem escrever extensão em C, use FFI (`attach_function`). [A] (hoje gem `ffi`, também no CRuby [C])
2. Em projeto open source, especificações/testes são a melhor porta de entrada para novos contribuidores. [A, Phoenix]
3. Dar acesso de commit a quem envia um bom patch funcionou: 60+ committers sem precisar revogar. [A, Phoenix]
4. Com trava global, threads nativas não ganham de threads verdes; paralelismo real exige outra estratégia (várias VMs isoladas, processos). [A, Phoenix]
5. Para rodar apps não thread-safe em paralelo, isole em VMs/processos separados que trocam mensagens. [A, Phoenix]
6. Use branches locais do Git para gerenciar mudanças grandes sem atrapalhar os outros. [A, Phoenix]

## Decisões e opiniões
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Linguagem completa se estende nela mesma ("tartarugas") [Akita citando Avi] | Menos C | 2008 | Ideia viva (YJIT incentiva código em Ruby) [C] |
| Especificação formal cedo atrapalha evolução, mas chegou a hora [Akita] | 10 anos de Ruby | 2008 | ruby/spec virou referência [C] |
| Git vai pegar por causa de branches locais [Phoenix] | Melhor que Subversion | 2008 | Sim, Git venceu [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Rubinius (Shotgun, Cuby/Garnet) | VM Ruby alternativa | — | Projetos novos | Linux/macOS | Parado [C] |
| FFI | Chamar C de Ruby | Integrar biblioteca nativa | Quando já há gem pronta | Qualquer | Ativo (gem ffi) [C] |
| RSpec / ruby/spec | Testes/especificação | Testes comportamentais | — | Qualquer | Ativos [C] |
| Merb, mod_rubinius, Mongrel cluster | Deploy/framework | — | — | — | Merb fundiu-se ao Rails 3; resto obsoleto [C] |
| Git | Controle de versão | Sempre | — | Qualquer | Padrão [C] |

## Receitas e comandos
```ruby
require 'ffi'                      # gem atual [C]
module LibC
  extend FFI::Library
  ffi_lib FFI::Library::LIBC
  attach_function :puts, [:string], :int
end
LibC.puts "hello!"
```
(No post, versão Rubinius: `attach_function nil, :puts, [:string], :void`.)

## Como o Akita decidiria (heurísticas)
- Precisa de biblioteca C em Ruby? Primeiro procure gem; senão, FFI antes de extensão C. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** testes como contrato; FFI; Git.
- **Concordo em parte:** previsões de Rubinius substituir MRI não se confirmaram; o CRuby evoluiu (YARV, YJIT, Ractors).
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| "rodas todas as especificações" | rodar [C] |
| "CompileMethod" | CompiledMethod [C] |

## Termos explicados para o PM
- **Green thread (thread verde):** "thread" simulada pela VM, não pelo sistema operacional.
- **GC geracional:** coletor que trata objetos novos e velhos de forma diferente, pois a maioria morre jovem.
- **FFI:** ponte para chamar funções de bibliotecas em C.

## Ligações
- "Conversando com Avi Bryant - Parte 1", "Conversando com Ola Bini", "Conversando com John Lam" (mesmo lote).
