# [Akitando] #57 - O Guia DEFINITIVO de Organizações | Desconstruindo o Modelo Spotify [RATED R]

- **Fonte:** https://akitaonrails.com/2019/07/31/akitando-57-o-guia-definitivo-de-organizacoes-desconstruindo-o-modelo-spotify-rated-r/
- **Data:** 31/07/2019 · **Tipo:** transcrição Akitando #57
- **Situação em 2026:** Atemporal · crítica a copiar modelos organizacionais e defesa de auto-organização com alinhamento; continua pertinente.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Modelos (Spotify, Lean, Scrum) são fotografias de um momento de uma empresa, não receitas: dê direção clara, contrate pessoas que buscam maestria, remova burocracia e gente ruim, dê autonomia no que é da competência delas e deixe a organização emergir, melhorando continuamente.

## Quando a LLM deve consultar este cartão
- O PM pergunta como organizar uma equipe (squads, tribos, papéis).
- Decidir o fluxo de código: branch, revisão, CI, deploy.
- Avaliar sprint longo, excesso de reuniões, microserviços por motivo organizacional.
- Contratação e cultura.

## Regras práticas
1. Não copie o "modelo Spotify" nem o vocabulário: o próprio Spotify diz que ele não existe nem descrevia a empresa. [A]
2. Antes de qualquer método, defina a direção (alinhamento). Sem direção da liderança, nada funciona. [A]
3. Dê autonomia sobre o que é da competência de quem foi contratado (ferramentas, composição de equipe, como fazer); decisões de dinheiro são de quem assume o prejuízo (sócios). Empresa não é democracia. [A]
4. Auto-organização só acontece com bons agentes: contrate quem busca maestria ("pessoas A contratam A"). [A]
5. Ambiente "A" = estável e simples: salário em dia, poucas reuniões, direção que não muda toda hora, comunicação livre e sem rituais, feedback direto. [A]
6. Transparência útil: todo programador acessa todo o código; todo devops toda a infra; designers todo o roadmap. Finanças da empresa são para sócios. [A]
7. Fluxo de código: trabalhe em branch/pull request; só faça merge na principal com código completo, testes automatizados passando no CI e revisão de pelo menos um colega; a principal está sempre pronta para produção. [A]
8. Faça deploys pequenos e frequentes: menos risco, mais fácil reverter e achar o que quebrou. [A]
9. Sprint ideal: 1 semana. Se as reuniões não cabem, elimine reuniões; se o backlog está mal definido, corte o que está mal definido e devolva a quem pediu para decidir. [A]
10. Comece eliminando desperdício: tire quem emperra decisões, quem não entrega e quem tem mau caráter (corte imediato, mesmo se for o melhor técnico). [A]
11. Desconfie de microserviços como remendo para equipes que não conseguem colaborar (Lei de Conway). [A]
12. Defina problemas concretos (bugs por release, demora para deploy, mudanças de backlog) e ataque um por vez. [A]
13. Quem dita regras de programação sem programar (coach, arquiteto, scrum master) não tem lugar na equipe. [A]
14. Simplicidade: maximize o trabalho que não precisa ser feito; "o melhor software é zero software". [A]
15. Melhoria contínua (kaizen): errar rápido, aprender, ensinar, não repetir o erro. [A]
16. Use o software livre como referência: mínimo de processo, issues e roadmap transparentes, um "ditador benevolente" que garante a integridade conceitual e corta discussões. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Qualquer modelo implantado dá algum resultado se a empresa estava parada, mas por efeito colateral (energia nova) | Entropia volta | Atemporal | Sim |
| Organizações funcionam melhor "no limite do caos" (entre microgerenciamento e anarquia) | Sistemas adaptativos complexos, emergência (Strogatz) | Ensaio | Ele admite que a aplicação é especulativa |
| Pessoas se motivam sozinhas: autonomia, maestria, propósito (Daniel Pink) | Teoria Y | Atemporal | Sim |
| RH costuma não reconhecer bons profissionais | Procura certificados ou simpatia | Opinião | Opinião forte |
| Nada novo em gestão em 10 anos; tudo já estava no Manifesto e em XP | 12 princípios | 2019 | Em boa parte |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Pull request + CI + revisão | Fluxo de código | Sempre | — | GitHub/GitLab | Atual |
| Feature flags / release trains | Entrega contínua | Deploys frequentes | — | — | Atual |
| Microserviços | Dividir sistema | Necessidade técnica real | Remendo organizacional | — | Atual |
| Leituras: Gleick (Chaos), Strogatz, Watts, Barabási, Dawkins, Sagan, Pink, Taiichi Ohno | Fundamentos | Estudo | — | — | Atemporais |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "como organizar o time?", ele diria: direção clara, poucas pessoas boas, autonomia técnica, sem rituais, deploys frequentes. [A]
- Se o PM quiser que a LLM siga um fluxo, ele exigiria: branch, testes, CI verde, revisão (do PM ou de outra verificação) antes de juntar à principal. [A/D]
- Se houver muitas reuniões ou sprint longo, ele cortaria reuniões e encurtaria o ciclo. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** não copiar modelos; alinhamento + autonomia; fluxo de PR/CI; deploys pequenos.
- **Concordo em parte:** "finanças não interessam aos funcionários" — em startups pequenas, alguma transparência sobre caixa ajuda decisões de escopo; é escolha de gestão. [C]
- **Discordo / alternativa:** as metáforas de física (entropia, caos) são ilustrativas; não as use como argumento técnico. Ele mesmo reconhece isso. [C]

## Correções
| No original | Correto |
|---|---|
| "Continuous Delivery do Martin Fowler" | *Continuous Delivery* é de Jez Humble e David Farley (série editorial de Martin Fowler) |
| "Pete Code" (Feature Driven Development) | Peter Coad |
| "Iam Malcolm" | Ian Malcolm (a inspiração em James Gleick é frequentemente citada, mas precisa conferir) |
| "Albert Lazlo Barabási"; "Ken Schwabber" | Albert-László Barabási; Ken Schwaber |

## Termos explicados para o PM
- **Squad / tribe / chapter / guild:** equipe por funcionalidade / grupo de equipes / grupo por especialidade / grupo de interesse.
- **Alinhamento x autonomia:** saber para onde ir x liberdade para decidir como chegar.
- **Auto-organização / emergência:** ordem que surge das interações, sem plano central.
- **Lei de Conway:** o sistema copia a estrutura de comunicação da organização.
- **Continuous delivery:** o código principal sempre pronto para ir a produção.
- **Kaizen:** melhoria contínua em pequenos passos.

## Ligações
- Akitando #51 - Esqueça Metodologias "Ágeis" (2019): https://akitaonrails.com/2019/06/18/akitando-51-esqueca-metodologias-ageis-rated-r/
- Akitando #23 - The MM-M (2018): https://akitaonrails.com/2018/11/01/akitando-23-the-mm-m-o-melhor-livro-de-software/
- A Economia do Desenvolvimento de Software (Conway e microserviços, 2017): https://akitaonrails.com/2017/06/22/a-economia-do-desenvolvimento-de-software/
- Guilda de Programadores (2017): https://akitaonrails.com/2017/05/14/guilda-de-programadores-religiao-e-esportes/
