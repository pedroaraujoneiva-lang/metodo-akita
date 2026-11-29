# 100% pure Object-Oriented: The Fallacy

- **Fonte:** https://akitaonrails.com/2007/09/04/100-pure-object-oriented-the-fallacy/
- **Data:** 04/09/2007 · **Tipo:** ensaio
- **Situação em 2026:** Atemporal · escolher linguagem por "pureza" de paradigma continua um erro.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
"Minha linguagem é 100% orientada a objetos, logo é melhor" é falácia; OO é só uma entre dezenas de características, e a melhor linguagem é a que leva o projeto até o fim.

## Quando a LLM deve consultar este cartão
- Escolher linguagem para um projeto.
- Responder a "guerras religiosas" de linguagem.

## Regras práticas
1. Escolha linguagem pelos requisitos do projeto (desempenho, confiabilidade, manutenção, segurança, escalabilidade, curva de aprendizado, suporte de mercado), não por pureza de paradigma. [A]
2. Não pense "só pode haver um": quem só conhece martelo vê tudo como prego. [A]
3. Não crie o "framework para bater todos os frameworks": implementar todas as funcionalidades não garante bom produto. [A]
4. Aprenda várias linguagens e paradigmas; cultura técnica é o que torna o programador melhor. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Não existe definição oficial de "100% OO" | Nenhuma norma define | 2007 | Sim |
| Scala é muito promissora | OO + funcional, tipagem estática, JVM | 2007 | Em parte; Scala ficou nicho, Kotlin ganhou espaço [C] |
| JVM é uma das melhores VMs | — | 2007 | Sim [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Smalltalk, Eiffel, Ruby | Linguagens "puramente" OO | Ruby para web; outras para estudo | — | Qualquer | Ruby atual; demais nicho |
| Eiffel (Design by Contract) | Asserções/contratos | Estudo de conceitos | Produção comum | — | Nicho |
| Scala | OO + funcional na JVM | Dados (Spark) [C] | App web simples | JVM | Nicho |
| Erlang | Concorrência por mensagens | Sistemas distribuídos | — | BEAM | Atual (com Elixir) |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "qual é a melhor linguagem?", ele responderia "depende dos requisitos" e listaria os critérios. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** tudo.
- **Correção de leitura:** ele diz que Java é orientada a aspectos; na verdade isso vem de extensões (AspectJ), não da linguagem em si. [C]

## Correções
| No original | Correto |
|---|---|
| "proporcial" | proporcional |
| SQL não é Turing completo | SQL padrão moderno, com CTEs recursivas, é Turing completo [C] |

## Termos explicados para o PM
- **Orientação a objetos:** organizar o código em "objetos" que juntam dados e comportamento.
- **Turing completo:** capaz, em teoria, de calcular qualquer coisa calculável.
- **Tipagem estática/dinâmica:** o tipo das variáveis é conferido antes de rodar ou durante a execução.

## Ligações
- class Ruby; include Smalltalk; end — https://akitaonrails.com/2007/12/02/class-ruby-include-smalltalk-end/
