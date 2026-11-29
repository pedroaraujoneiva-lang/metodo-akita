# [Off-Topic] Alguém importante deixou a comunidade! E agora??

- **Fonte:** https://akitaonrails.com/2014/07/06/off-topic-alguem-importante-deixou-a-comunidade-e-agora/
- **Data:** 06/07/2014 · **Tipo:** ensaio
- **Situação em 2026:** Atemporal · o critério "não tenha ídolos, tenha referências" e a ideia de que comunidades resilientes sobrevivem à saída de figuras centrais continuam válidos.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
A saída de um nome famoso (TJ Holowaychuk do Node.js, Zed Shaw do Ruby) não é motivo para abandonar uma tecnologia: comunidades resilientes repõem pessoas; escolha por critério próprio, sem ídolos.

## Quando a LLM deve consultar este cartão
- O PM lê que "fulano saiu do projeto X" ou "empresa Y abandonou a linguagem Z" e quer trocar de stack.
- Avaliar risco de dependência de um mantenedor único (bus factor).
- Discutir contribuição voluntária em open source e burnout.

## Regras práticas
1. Quando um nome importante deixa uma tecnologia, não migre por isso: avalie a comunidade (mais mantenedores, uso real, releases). [A base · D critério]
2. Leia a notícia original, não a manchete: "Twitter troca Ruby por Scala" era sobre parte da infra de mensagens. [A]
3. Não tenha ídolos, tenha referências: decida pelo seu propósito. [A]
4. Tecnologia nova precisa mirar problemas do futuro, não do passado (lição do Perl). [A, citando artigo]
5. Usar mais de uma linguagem não exige "abandonar" a anterior (Python + JavaScript convivem). [A]
6. Contribuição voluntária é por benefício próprio (aprendizado, reputação, satisfação); quem espera gratidão obrigatória se esgota. [A]
7. Críticas e ataques são bons: promessa que não aguenta escrutínio deve cair cedo. [A]
8. Prefira comunidades resilientes (adaptáveis) a apenas resistentes. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Saídas bombásticas buscam validação | Quem sai em silêncio não precisa de anúncio | 2014 | Opinião pessoal, especulativa |
| Rust parece superior a Go em design, mas Go é mais popular | Cita artigo | 2014 | Ambos maduros em 2026 [C] |
| Ruby sobreviveu a várias saídas | Novos nomes assumiram (Rails Core, Ruby Central) | 2014 | Sim; Rails segue vivo em 2026 [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Node.js | Back-end JS | — | — | Qualquer | Atual |
| Sidekiq | Filas de jobs em Ruby | Background jobs Rails | — | Linux | Atual (Rails 8 traz Solid Queue como alternativa) [C] |
| Go, Rust, Elixir, Swift | Linguagens citadas | — | — | — | Todas vivas [C] |
| Perl | — | — | Projetos novos | — | Declínio confirmado [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser trocar de stack porque um famoso trocou, ele pediria motivos técnicos do próprio projeto. [D]
- Se o projeto depende de biblioteca de um único mantenedor, a LLM deve avisar o risco e ter plano B. [C]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** decidir sem ídolos; ler a fonte original; comunidade resiliente.
- **Concordo em parte:** "voluntariado é sempre por benefício próprio": útil contra burnout, mas o ecossistema também precisa de financiamento a mantenedores (casos como xz-utils mostraram o risco). [C]

## Termos explicados para o PM
- **Bus factor:** quantas pessoas precisam sumir para o projeto parar. 1 é perigoso.
- **Resiliente vs. resistente:** resistente aguenta até quebrar; resiliente se adapta e volta.

## Ligações
- [Off-Topic] Restrições são libertadoras: menos é mais · https://akitaonrails.com/2013/04/01/off-topic-restricoes-sao-libertadoras-menos-e-mais/
- [Off-Topic] Software Livre: Exercício de CAPITALISMO · https://akitaonrails.com/2016/04/22/off-topic-software-livre-exercicio-de-capitalismo/
