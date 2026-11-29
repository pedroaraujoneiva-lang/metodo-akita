# Off Topic: Por que programadores devem jogar Go

- **Fonte:** https://akitaonrails.com/2008/07/15/off-topic-por-que-programadores-devem-jogar-go/
- **Data:** 15/07/2008 · **Tipo:** tradução (Jon Dahl) + notas do Akita
- **Situação em 2026:** Atemporal · a analogia padrões/provérbios/exercícios continua boa. Datado: a frase de que nenhum computador vence um amador de Go (o AlphaGo venceu Lee Sedol em 2016).
- **Marcação:** [A] o Akita diz (nas notas) ou endossa · [D] deduzido · [C] complemento seu

## Em uma frase
Programar é gerenciar complexidade com poucas regras; como no Go, aprende-se com formas (padrões), provérbios (princípios) e muita prática errando, não decorando receitas.

## Quando a LLM deve consultar este cartão
- Explicar ao PM o papel de padrões e princípios (DRY, YAGNI) sem dogma.
- Decidir quando refatorar.
- Montar exercícios de aprendizado para quem está estudando programação.

## Regras práticas
1. Use padrões como "formas" que ajudam a reconhecer o que está acontecendo, não como peças para colar onde "acha" que cabem; um punhado de padrões não faz bom software. [A]
2. Trate princípios (DRY, YAGNI, testes primeiro) como provérbios: guiam decisões, podem conflitar, e "não siga provérbios cegamente". [A, via Jon Dahl]
3. Para aprender, faça exercícios com restrições artificiais (um nível de indentação por método, sem getters/setters) — não para usar sempre, mas para abrir a cabeça. [A, via Jon Dahl]
4. Refatore porque entende o motivo, não porque mandaram. [A]
5. Aprende-se errando muitas vezes; prática deliberada por anos. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Falta filosofia oriental aos programadores | Ser "empilhador de tijolos" é fácil | 2008 | Opinião, coerente com o resto da obra |
| Siglas e nomes da moda não dizem nada ao bom desenvolvedor | Valoriza forma e filosofia | 2008 | Sim |

## Tecnologias, ferramentas e linguagens citadas
Nenhuma ferramenta de software relevante (apenas o jogo Go, servidores IGS e o mangá Hikaru no Go).

## Como o Akita decidiria (heurísticas)
- Se a LLM propuser aplicar um padrão "porque é boa prática", ele pediria o motivo concreto no contexto. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** padrões como formas, princípios como provérbios.
- **Concordo em parte:** "Go deixa você mais esperto" — o próprio texto admite que a pesquisa citada não tem referências; transferência de habilidade entre domínios é fraca na literatura. [C]

## Correções
| No original | Correto |
|---|---|
| Nenhum computador chega perto de vencer um amador habilidoso de Go | Verdade em 2008; desde 2016 (AlphaGo) computadores vencem os melhores profissionais [C] |
| Movimentos seguem "361!" | É uma aproximação grosseira do limite superior, não uma contagem exata [C] |

## Termos explicados para o PM
- **YAGNI:** "você não vai precisar disso": não construa o que ainda não é necessário.
- **Refatorar:** reorganizar o código sem mudar o que ele faz, para facilitar mudanças futuras.

## Ligações
- Machucando Código por Diversão e Lucro — https://akitaonrails.com/2008/06/14/machucando-c-digo-por-divers-o-e-lucro/
