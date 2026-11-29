# Conversando com Geoffrey Grosenbach

- **Fonte:** https://akitaonrails.com/2007/04/21/conversando-com-geoffrey-grosenbach/
- **Data:** 21/04/2007 · **Tipo:** entrevista
- **Situação em 2026:** Histórico · retrato do ecossistema Rails de 2007 (Rails Podcast, PeepCode, Gruff, JRuby/Rubinius nascendo); valem as lições sobre "mágica" do Rails, poliglotismo e pequenos negócios de nicho.
- **Marcação:** [A] o Akita diz (ou o entrevistado, indicado) · [D] deduzido · [C] complemento seu

## Em uma frase
Grosenbach, autodidata formado em Filosofia, aponta as duas maiores dificuldades de quem aprende Rails (a "mágica" escondida e o Active Record), defende usar várias linguagens integradas por APIs e incentiva desenvolvedores a criar negócios pequenos de nicho.

## Quando a LLM deve consultar este cartão
- Explicar ao PM por que Rails parece "mágico" e onde isso confunde.
- Decidir se o projeto pode misturar linguagens/serviços diferentes.
- PM pensando em produto pequeno, de nicho, tocado por uma pessoa.

## Regras práticas
1. Ao usar Rails, explique onde a convenção faz algo automaticamente (variáveis passadas à view, callbacks do Active Record); a "mágica" é benefício e fonte de confusão. [A, Grosenbach]
2. Não seja religioso com uma linguagem: sistemas reais combinam serviços em linguagens diferentes conversando por APIs abertas. [A, Akita e Grosenbach]
3. Dependências nativas difíceis de instalar (ex.: RMagick/ImageMagick) são custo real; prefira bibliotecas mais simples quando possível. [A, Grosenbach]
4. Frameworks mudam sintaxe com frequência; quem tem produto em produção não reescreve a cada versão. Planeje atualizações. [A, Grosenbach]
5. Um produto de nicho pequeno, sustentado por uma pessoa, é negócio válido; não precisa mirar ser comprado pelo Google. [A, Grosenbach]

## Decisões e opiniões
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Não sejam idiotas religiosos" com tecnologia [Akita] | Cada ferramenta é boa em algo | 2007 | Sim |
| Rubistas preferem Mac por TextMate e filosofia leve [Grosenbach] | Cultura | 2007 | Em parte; hoje Linux também é forte [C] |
| JRuby trará projetos Java para Ruby [Grosenbach] | Interoperabilidade | 2007 | Em parte: JRuby existe, mas é nicho [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Gruff (+RMagick) | Gráficos em Ruby | — | Se instalar ImageMagick for problema | Linux/Mac | Pouco usado; gráficos hoje no front-end (JS) [C] |
| HAML | Template enxuto | Gosto do time | — | Qualquer | Ainda existe; ERB domina [C] |
| Django | Framework Python | Times Python | — | Qualquer | Ativo |
| Capistrano | Deploy | Na época | — | Linux | Superado por Kamal (Rails 8), containers [C] |
| Rubinius, JRuby, XRuby | Implementações alternativas de Ruby | — | — | — | Rubinius e XRuby mortos; JRuby vivo [C] |
| RubyCocoa | Apps Mac em Ruby | — | — | macOS | Morto (MacRuby/RubyMotion também nicho) [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser um produto pequeno e enxuto, ele apoiaria "fazer menos" (filosofia 37signals). [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** poliglotismo e negócios de nicho.
- **Concordo em parte:** previsões sobre JRuby e RubyCocoa não se confirmaram.
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| "Alex Pane" | Alex Payne [C] |

## Termos explicados para o PM
- **Screencast:** vídeo gravando a tela enquanto se programa.
- **Convenção sobre configuração:** o framework assume padrões para você não ter de configurar tudo.

## Ligações
- "Conversando com Dr. Nic", "Conversando com Evan Phoenix" (Rubinius), "Conversando com Ola Bini" (JRuby), mesmo lote.
