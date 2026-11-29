# Indo de Ruby 1.8 e Rails 2.3 para Ruby 2.0 e Rails 3.2

- **Fonte:** https://akitaonrails.com/2013/05/13/indo-de-ruby-1-8-e-rails-2-3-para-ruby-2-0-e-rails-3-2/
- **Data:** 13/05/2013 · **Tipo:** tutorial / relato de migração
- **Situação em 2026:** Datado · as versões e APIs citadas são todas obsoletas, mas o método de migração técnica (um passo de cada vez, testes antes de mudar cada API, comparar `/config` com app novo, ler mensagens de erro) é atemporal e serve para qualquer upgrade de framework.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Para atualizar um sistema em produção, faça "migração técnica" (só atualizar versões, sem funcionalidades novas), uma versão de cada vez, cobrindo com testes cada parte antes de mudá-la; reescrever é quase sempre mais caro e arriscado.

## Quando a LLM deve consultar este cartão
- Atualizar versão de linguagem ou framework de um app em produção.
- O PM pergunta "reescrever ou atualizar?".
- App antigo, sem testes, com dependências abandonadas.

## Regras práticas
1. Primeira opção para app em produção: migração técnica — sem funcionalidades novas, no máximo remover as inúteis, só atualizar versões. [A]
2. Reescrever exige paridade de funcionalidades, migração de dados, período de estabilização com bugs e congelamento de novidades; avalie esse custo antes. [A]
3. Nunca pule várias versões de uma vez; suba uma versão intermediária por vez (ex.: 2.3 → 3.0 → 3.1 → 3.2). [A]
4. Antes de trocar cada API, escreva testes que cobrem o comportamento atual dela; mude; repita. Não tente cobrir o projeto todo de uma vez. [A]
5. Leia as release notes de cada versão. [A]
6. Gere um app novo na versão de destino e compare todos os arquivos de configuração. [A]
7. Troque plugins vendorizados por gems um por um, verificando se alguém alterou o código do plugin (clone o original e faça `git diff`). [A]
8. Gambiarras e monkey patches no framework quebram no upgrade: o "juro" é cobrado. [A]
9. Front-end (JS, helpers, assets) é a parte mais dolorosa; sem testes de interface, tenha alguém fazendo QA antes de publicar. [A]
10. Substitua dependências paradas há tempo (ex.: autenticação abandonada por uma mantida). [A]
11. Leia as mensagens de erro e pesquise antes de perguntar; o erro quase nunca é inédito. [A]
12. Aproveite o upgrade para ligar proteções de segurança e rodar scanner de segurança. [A]
13. Evite versões com regressões conhecidas (ele cita uma versão específica de Rails a evitar). [A]
14. Se você pergunta "posso usar a versão nova?", ainda não deve: espere o ecossistema e elimine os avisos de depreciação antes. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Programadores querem reescrever por ego e insegurança (síndrome NIH) | Ninguém gosta de código alheio sem testes | 2013 | Sim |
| Sênior de verdade: pouco ego e muita segurança | — | 2013 | Sim |
| Migração dele: ~3 semanas, cobertura 0 → 50%, requisições de 15 s → 400 ms | Relato | 2013 | — |
| Acima de 200 ms não é rápido; ideal < 100 ms | — | 2013 | Boa meta ainda [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby 1.8/REE, Rails 2.3–3.2 | — | — | Sempre (sem suporte) | — | Obsoletos |
| Bundler | Dependências Ruby | Sempre | — | Ruby | Atual |
| Asset Pipeline (Sprockets) | Assets | — | Hoje Propshaft/importmap [C] | Rails | Datado |
| Devise | Autenticação | Opção madura | Rails 8 tem gerador de autenticação nativo [C] | Rails | Atual |
| Restful Authentication, RJS, Prototype, Bundle-fu, attr_accessible | — | — | Sempre | Rails | Obsoletos (strong parameters substituiu attr_accessible) [C] |
| Brakeman | Scanner de segurança | Sempre | — | Ruby | Atual |
| mysql2, pg | Drivers de banco | Sempre | — | Ruby | Atuais |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser "reescrever o sistema velho", ele proporia primeiro a migração técnica incremental com testes, e só reescreveria partes com justificativa. [A]
- Ao atualizar dependências, uma por vez, rodando testes a cada passo. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** o método inteiro.
- **Complemento:** hoje ferramentas ajudam (dual boot com `next_rails`, avisos de depreciação, LLM para mudanças mecânicas), mas o princípio "um passo, um teste" continua. [C]

## Correções
| No original | Correto |
|---|---|
| `link_to ..., :method => :destroy` | O verbo HTTP é `:delete` [C] |
| `/app/assets/javascripts/application.css` | `/app/assets/stylesheets/application.css` [D] |
| "Inssegurança", "protototype-rails" | Insegurança, prototype-rails |
| "Q&A (Quality Assurance)" | QA |

## Termos explicados para o PM
- **Migração técnica:** atualizar a "fundação" sem mudar o que o sistema faz.
- **Paridade de funcionalidades:** o sistema novo fazer tudo que o antigo fazia.
- **Depreciação:** aviso de que algo vai deixar de existir numa versão futura.
- **Monkey patch:** alteração direta no código de uma biblioteca de terceiros.

## Ligações
- [Off-Topic] O Mito do "Legado" — https://akitaonrails.com/2012/08/15/off-topic-o-mito-do-legado/
- Segurança em Rails — https://akitaonrails.com/2014/05/22/seguranca-em-rails/
