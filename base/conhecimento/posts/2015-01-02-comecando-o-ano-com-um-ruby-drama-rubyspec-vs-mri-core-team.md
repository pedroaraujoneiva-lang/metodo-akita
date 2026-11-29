# Começando o Ano com um Ruby Drama: RubySpec vs MRI Core Team

- **Fonte:** https://akitaonrails.com/2015/01/02/comecando-o-ano-com-um-ruby-drama-rubyspec-vs-mri-core-team/
- **Data:** 02/01/2015 · **Tipo:** análise de controvérsia
- **Situação em 2026:** Histórico · RubySpec foi encerrado e continuou como "ruby/spec" dentro do ecossistema oficial; Rubinius foi abandonado. A lição de conduta em open source permanece útil.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Em projetos open source, colabore com o projeto existente (reporte bugs, mande PRs) em vez de exigir que ele adote a sua alternativa e atacar publicamente quem não adota.

## Quando a LLM deve consultar este cartão
- Contribuir com projeto open source ou interagir com mantenedores.
- Encontrar bug em dependência.
- Propor mudança grande num projeto que não é seu.

## Regras práticas
1. Achou bug num projeto? Abra um relato no rastreador oficial, não um post acusatório. [A, via Charles Nutter]
2. Para melhorar um projeto existente, contribua dentro dele (como o JRuby fez rodando a suíte do MRI e contribuindo nela). [A]
3. Não espere que o projeto de referência jogue fora décadas de trabalho (sua suíte de testes) para adotar a sua. [A]
4. Respeite o mantenedor ("ditador benevolente"); cada um controla o próprio projeto. [A]
5. Talento técnico com atitude destrutiva não compensa. [A]
6. Melhorar projeto antigo (brownfield) é mais difícil e mais valioso que começar do zero. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| O problema do Rubinius era de caráter e atitude, não técnico | Comparação com JRuby | 2015 | Opinião dura; o desfecho (Rubinius abandonado, spec absorvido) foi coerente com a previsão [C] |
| RubySpec deveria ser incorporado sob o core team | — | 2015 | Aconteceu na prática (ruby/spec) [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| MRI (CRuby) | Implementação de referência | Padrão | — | — | Atual |
| JRuby | Ruby na JVM | Integração Java | — | JVM | Atual |
| Rubinius | Ruby em Ruby | — | — | — | Abandonado |
| RubySpec / ruby/spec | Especificação executável | Implementações alternativas | — | — | Continua como ruby/spec [C] |

## Como o Akita decidiria (heurísticas)
- Se a LLM encontrar bug numa biblioteca usada no projeto, deve propor ao PM abrir issue (com reprodução mínima) ou PR, e contornar localmente enquanto isso. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** colaboração em vez de ataque.

## Termos explicados para o PM
- **Implementação de referência:** a versão "oficial" que define o comportamento da linguagem.
- **FUD:** medo, incerteza e dúvida espalhados para desacreditar algo.
- **Brownfield / greenfield:** projeto existente / projeto do zero.

## Ligações
- [Off-Topic] O Mito do "Legado" — https://akitaonrails.com/2012/08/15/off-topic-o-mito-do-legado/
