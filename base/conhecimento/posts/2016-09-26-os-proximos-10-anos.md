# Os Próximos 10 Anos

- **Fonte:** https://akitaonrails.com/2016/09/26/os-proximos-10-anos/
- **Data:** 26/09/2016 · **Tipo:** ensaio
- **Situação em 2026:** Atemporal · define o que "On Rails" significa para ele (código bonito, agradável e manutenível; disciplina; nada de "quick and dirty") e a postura "eu não sou minha linguagem favorita", que ele mantém.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Ao deixar a organização da RubyConf Brasil após 10 eventos, Akita resume seus princípios: não se identificar com uma linguagem, usar a melhor ferramenta para cada trabalho, abraçar restrições e sempre buscar código bonito, agradável e manutenível que gere resultado.

## Quando a LLM deve consultar este cartão
- Escolher linguagem/stack para um projeto novo, ou aceitar mais de uma linguagem no mesmo produto.
- Definir padrões de qualidade de código para o projeto do PM.
- O PM quer escolher tecnologia por popularidade (rankings, hype).
- Montar seleção por mérito (palestras, candidatos, propostas).

## Regras práticas
1. Não se prenda a uma linguagem como identidade; use a melhor ferramenta para o trabalho ("best tools for the job"). [A]
2. Não escolha linguagem por métricas de vaidade como o ranking TIOBE. [A]
3. "On Rails" = abraçar restrições: padrões opinativos libertam do excesso de escolhas. [A, citando DHH e Getting Real]
4. Busque sempre código bonito, agradável e manutenível, usando TDD (teste antes ou depois, tanto faz), integração contínua, YAGNI, SOLID e entrega contínua. Nunca "quick and dirty". [A]
5. Para selecionar por mérito, evite votação pública (favorece celebridades), comitês (geram política) e escolha às cegas (perde coerência); um curador responsável conta uma "história" coerente. [A]
6. Quando algo ficar confortável demais, desconfie: talvez seja hora de mudar. [A]
7. Mantenha isenção: quem organiza não deve se promover no próprio evento (ele quase nunca palestrava na própria conferência e não recebia nada). [A]
8. Pare de ser extremista; não imponha seu ponto de vista. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Sou rubyista e sempre serei" | Ruby segue sua linguagem preferida | 2016 | Precisa conferir nos posts recentes do acervo; ele seguiu ativo em Ruby/Rails [C] |
| Vai escrever bom Elixir, Crystal, talvez JavaScript | Agnosticismo de linguagem | 2016 | Coerente com o perfil poliglota [D] |
| A comunidade Ruby fez o Git decolar (GitHub) e foi a primeira a adotar Agile por inteiro | Histórico da comunidade | 2016 | Defensável [C] |
| Público ideal: agnóstico, racional, orientado a resultados | 10 anos de curadoria | 2016 | Valor dele |
| "Com ou sem religião..." (Weinberg) aplicado a linguagens | Religião de linguagem faz gente boa fazer coisas ruins | 2014/2016 | Sim, como alerta contra dogma |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby / Rails | Linguagem e framework preferidos | Apps web de produto | Quando outra ferramenta é melhor para o caso | Qualquer | Atual [C] |
| Elixir | Concorrência na VM do Erlang | Sistemas concorrentes, tempo real | Equipe sem experiência e prazo curto [C] | Qualquer | Ativo, nicho forte [C] |
| Crystal | Sintaxe parecida com Ruby, compilada | Ferramentas que precisam de velocidade | Projetos que precisam de ecossistema amplo [C] | Linux/macOS | Nicho [C] |
| Go, Clojure, JavaScript | Outras linguagens que ele cita | Conforme o caso | — | — | Go e JS muito usados; Clojure nicho [C] |
| GitHub | Hospedagem Git | Sempre | — | — | Padrão [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "vamos usar a linguagem número 1 do ranking", ele avaliaria o problema, a equipe e o ecossistema, não o ranking. [A/D]
- Se o PM aceitar código "rápido e sujo" para ganhar prazo, ele recusaria a sujeira, mas cortaria escopo (YAGNI). [D]
- Se um processo ou ferramenta virar zona de conforto, ele reavaliaria mesmo que esteja "dando certo". [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** agnosticismo de linguagem e foco em código manutenível com testes e CI.
- **Concordo em parte:** curadoria por um único responsável dá coerência, mas concentra viés; transparência dos critérios ajuda. [C]
- **Discordo / alternativa:** nada relevante.

## Termos explicados para o PM
- **YAGNI ("você não vai precisar disso"):** não construa o que ainda não é necessário.
- **SOLID:** cinco princípios de design orientado a objetos para código fácil de mudar.
- **Integração contínua (CI):** rodar os testes automaticamente a cada mudança.
- **Entrega contínua (CD):** manter o software sempre pronto para ir para produção.
- **Métrica de vaidade:** número que parece importante mas não ajuda a decidir.

## Ligações
- [Off-Topic] Se Você Precisa de "Validação", Provavelmente está Errado (2016): https://akitaonrails.com/2016/04/20/off-topic-se-voce-precisa-de-validacao-provavelmente-esta-errado/
- Rubyconf Brasil 2015 "Novo Formato" - Sucesso!: https://akitaonrails.com/2015/10/07/rubyconf-brasil-2015-novo-formato-sucesso/
- Iniciativa THE CONF (2016): https://akitaonrails.com/2016/10/20/iniciativa-the-conf/
