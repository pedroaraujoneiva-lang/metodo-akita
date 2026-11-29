# Off-Topic: O Manifesto Ágil, ou Como se Tornar o Google

- **Fonte:** https://akitaonrails.com/2008/10/07/off-topic-o-manifesto-gil-ou-como-se-tornar-o-google/
- **Data:** 07/10/2008 · **Tipo:** ensaio longo
- **Situação em 2026:** Atemporal · os pontos centrais (filosofia antes de metodologia; times por funcionalidade em vez de por componente; Lei de Conway; heróis especialistas são risco) seguem atuais. Partes de economia/política e as afirmações sobre "power laws" são opinião do autor.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Ágil é filosofia, não procedimento: dê a pessoas motivadas ambiente, suporte e confiança, organize times que cuidam de uma funcionalidade inteira (não de uma camada), e a ordem emerge por auto-organização.

## Quando a LLM deve consultar este cartão
- Organizar um time (ou um time de agentes/LLMs) por funcionalidade ou por camada.
- Diagnosticar por que "fazemos Scrum e nada melhora".
- Risco de dependência de uma única pessoa que "só ela sabe".
- Introduzir colaboração interna estilo open source.

## Regras práticas
1. Entenda o "porquê" (valores e princípios do Manifesto Ágil) antes do "como" (Scrum, XP); metodologia sem filosofia vira cópia mecânica. [A]
2. Monte "feature teams": um time responsável por uma funcionalidade inteira, do requisito ao cliente, com gente generalista. Times por componente (front, banco, QA separados) recriam o waterfall em miniatura e o "a minha parte eu fiz". [A]
3. Lembre a Lei de Conway: o sistema copia a estrutura de comunicação da empresa; organização grande e lenta faz software grande e lento. [A]
4. Elimine "heróis": o especialista que guarda sozinho o conhecimento de uma parte é risco; espalhe conhecimento (pair programming, propriedade coletiva do código). [A]
5. Crie um repositório interno aberto a todos, com barreira baixa, e incentive contribuições fora do departamento (modelo "bazar", sem precisar abrir ao público). [A]
6. Espere caos no começo de uma mudança cultural (duplicação, falhas de comunicação, deficiências expostas); com insistência e confiança, líderes emergem e o grupo se organiza. [A]
7. Programador ruim faz código ruim em qualquer linguagem; invista em formar bons programadores, não em trocar ferramenta. [A]
8. Testes fazem mais sentido quando o time é dono do produto inteiro e quando outros podem ver o código. [A]
9. Mantenedor de projeto precisa ser "ditador benevolente": nem autoritário demais, nem indeciso. [A]
10. Cultura não se compra (sofá, pebolim); cultiva-se. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| O 5º princípio (indivíduos motivados, ambiente, confiança) é o mais denso; 11º e 12º são corolários | Auto-organização | 2008 | Sim |
| Software é arte/ofício, não engenharia | Engenharia é tentativa de controle | 2008 | Debatível; o "software craftsmanship" segue influente [C] |
| Heróis especialistas devem ser os primeiros demitidos | Concentram conhecimento | 2008 | Exagero retórico; o ponto (risco) vale [C] |
| Desenvolvedores de open source tendem a ser mais completos | Exposição a muitos estilos | 2008 | Tendência, não regra (ele mesmo ressalva) |
| Marx errado; natureza privilegia meritocracia | Distribuições de Pareto | 2008 | Opinião política, fora do escopo técnico |
| Só 29% dos projetos têm sucesso (Standish Chaos) | — | 2008 | Os números do Chaos Report são contestados [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Git / GitHub / Gitorious | Repositório colaborativo interno | Sempre | — | Todos | Git/GitHub atuais; Gitorious extinto (GitLab ocupou) [C] |
| Práticas XP (pair programming, TDD, CI, refatoração, small releases, propriedade coletiva) | Execução ágil | Depois de absorver a filosofia | Como checklist | — | Atuais |
| Scrum | Metodologia ágil | Times por funcionalidade | Com times por componente | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser dividir o trabalho em "time de front, time de back, time de banco", ele proporia times por funcionalidade. [A]
- Se só uma pessoa entende uma parte crítica, ele trataria isso como risco urgente. [A]
- Se a empresa quer "ser o Google", ele diria que é cultura e confiança, não benefícios. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** feature teams, Lei de Conway, filosofia antes de processo.
- **Concordo em parte:** a ponte entre teoria de redes (Barabási, Pareto) e gestão é sugestiva, mas é analogia, não prova.
- **Discordo / alternativa:** "software não é engenharia" — práticas de engenharia (testes, observabilidade, revisão) são o que permite a criatividade com segurança; não é um ou outro. [C]

## Termos explicados para o PM
- **Feature team:** time que entrega uma funcionalidade inteira de ponta a ponta.
- **Component team:** time que cuida só de uma camada (ex.: só banco de dados).
- **Lei de Conway:** o desenho do sistema imita o organograma de quem o constrói.
- **Auto-organização:** o grupo decide como trabalhar, sem chefe ditando cada passo.
- **Ditador benevolente:** líder de projeto aberto que tem a palavra final, mas ouve a comunidade.

## Ligações
- [Off-Topic] Agilidade, Caos, Auto-Organização — https://akitaonrails.com/2009/07/08/off-topic-agilidade-caos-auto-organizacao/
- [Off Topic] Dunbar e Cross Functional Teams — https://akitaonrails.com/2010/01/02/off-topic-dunbar-e-cross-functional-teams/
- [Off-Topic] Lendo os Princípios Ágeis — https://akitaonrails.com/2010/01/30/off-topic-lendo-os-principios-ageis/
