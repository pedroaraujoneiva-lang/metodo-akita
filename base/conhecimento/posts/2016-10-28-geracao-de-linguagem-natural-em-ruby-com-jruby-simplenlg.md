# Geração de Linguagem Natural em Ruby (com JRuby + SimpleNLG)

- **Fonte:** https://akitaonrails.com/2016/10/28/geracao-de-linguagem-natural-em-ruby-com-jruby-simplenlg/ (código: Codeminer42/nlg_service e nlg_xml_realiser_builder)
- **Data:** 28/10/2016 · **Tipo:** tutorial
- **Situação em 2026:** Superado · para gerar texto natural a partir de dados, LLMs substituíram em grande parte bibliotecas de NLG baseadas em regras; mas as técnicas de arquitetura (embrulhar biblioteca de outra linguagem num microsserviço, usar JRuby para chamar Java, criar DSL Ruby sobre XML verboso) continuam úteis.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Para gerar frases em inglês com concordância correta (plural, verbos), o Akita usou a biblioteca Java SimpleNLG via JRuby, embrulhada num endpoint Rails-API no Heroku, e criou uma DSL Ruby para não escrever o XML gigantesco da biblioteca.

## Quando a LLM deve consultar este cartão
- Usar biblioteca de outra linguagem (Java) num projeto Ruby.
- Gerar texto a partir de dados (relatórios, mensagens com plural).
- Criar uma DSL para esconder formato verboso.

## Regras práticas
1. Para mensagens transacionais simples com plural, use o I18n do Rails (`count:`); para textos complexos, procure ferramenta especializada. [A] (em 2026, avalie também um LLM com saída verificada [C])
2. Não confunda NLG (dados → texto) com NLP (texto → dados). [A]
3. Em vez de reescrever ou fazer fork de uma biblioteca de outra linguagem, embrulhe-a num serviço pequeno com API HTTP. [A]
4. JRuby permite `require` de arquivos `.jar` e uso direto de classes Java. [A]
5. JVM demora a subir e aquecer: não use plano que desliga o servidor ocioso (a 1ª requisição dá timeout). [A]
6. Cuidado com Git LFS em plataformas que não o suportam (deploy corrompido). [A]
7. Esconda formatos verbosos (XML) atrás de uma DSL Ruby. [A]
8. Teste copiando os casos de teste do projeto original. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Stanford CoreNLP é dos mais robustos para NLP | Completo, mas pesado (300 MB) | 2016 | Ainda existe; hoje spaCy/LLMs dominam [C] |
| Não pretende escrever Java "por enquanto" | Preferência | 2016 | Opinião |
| Reescrever em Rust e chamar via FFI seria uma alternativa | Portabilidade | 2016 | Desistiu pela complexidade |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| SimpleNLG | NLG baseada em regras (Java) | Texto determinístico e auditável | Texto livre/criativo | JVM | Ainda mantida [C] |
| JRuby + Rails-API | Serviço Ruby chamando Java | Integração com libs Java | — | JVM | Rails-API está no core (`rails new --api`) [C] |
| Stanford CoreNLP, KPML | NLP / NLG pesada | Pesquisa | — | JVM/Lisp | Nicho [C] |
| nameable, calyx | Gems de texto simples | Casos simples | — | Ruby | Pouco usadas [C] |
| Heroku, Git LFS | Deploy | — | LFS no Heroku | — | — |

## Receitas e comandos
```ruby
require "java"
Dir["#{Rails.root}/lib/SimpleNLG/*.jar"].each { |jar| require jar }   # JRuby carrega .jar
I18n.t(:user_msg, count: 2)   # "There are 2 users" (plural simples)
```

## Como o Akita decidiria (heurísticas)
- Biblioteca boa só existe em outra linguagem: microsserviço com API em vez de port. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** arquitetura de integração e DSL.
- **Concordo em parte:** NLG por regras ainda vale quando o texto precisa ser exato e auditável (relatórios regulados); para o resto, LLMs.
- **Discordo / alternativa:** —

## Termos explicados para o PM
- **NLG:** gerar texto em linguagem humana a partir de dados.
- **NLP:** entender texto humano e transformar em dados.
- **DSL:** mini-linguagem feita para um domínio específico.
- **.jar:** pacote de código Java.

## Ligações
- "Conversando com Ola Bini (JRuby)" (2007), "IIS 8 ... Rails sobre JRuby no Windows" (2015), "Internationalização (I18n) Mínima em Rails 3.2" (2012), mesmo lote.
