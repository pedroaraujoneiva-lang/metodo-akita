# [Akitando] #130 - Rant: Projetos, TESTES e Estimativa??? | Rated-R

- **Fonte:** https://akitaonrails.com/2022/10/25/akitando-130-rant-projetos-testes-e-estimativa-rated-r/ · vídeo https://www.youtube.com/watch?v=H_-7o_pLn1s
- **Data:** 25/10/2022 · **Tipo:** transcrição Akitando #130
- **Situação em 2026:** Atemporal · testes automatizados, pull requests com CI e estimativa como ordem de grandeza continuam sendo o padrão; com código gerado por LLM, testes ficaram ainda mais importantes [C].
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Diante do desconhecido, erre cedo e barato (provas de conceito de prazo fixo), garanta com testes automatizados que o que já funciona não quebra (regressão), integre por pull request + CI, e trate estimativa como ordem de grandeza, nunca como previsão.

## Quando a LLM deve consultar este cartão
- Decidir entre tecnologias incertas (React × Vue, REST × GraphQL, Vercel × AWS).
- Corrigir um bug ou adicionar funcionalidade (sempre com teste).
- Definir o fluxo de trabalho: branches, pull requests, revisão, CI, staging.
- Atualizar versão de linguagem, framework ou biblioteca.
- Responder ao PM "quanto tempo leva?" ou "dá para caber nesta semana?".
- Projeto legado sem nenhum teste.
- Escrever tarefas/requisitos.

## Regras práticas
1. Quando houver uma dúvida técnica grande, faça uma prova de conceito num branch separado com prazo fixo (2 dias a 1 semana; várias em paralelo em até 2 semanas). No fim, decida com evidência e descarte o que não compensou. [A]
2. Não discuta horas para chegar a consenso (bikeshedding): alguém experiente decide, testa, e se falhar a falha vira informação para a próxima decisão. [A]
3. Toda funcionalidade nova vem com testes; toda correção de bug começa com um teste que reproduz o bug (falha antes, passa depois). [A]
4. Pull request sem testes é rejeitado. Antes de pedir revisão: testes adicionados, rebase com o branch principal, CI verde. [A]
5. Configure CI (GitLab CI, CircleCI, Travis, Semaphore; hoje também GitHub Actions [C]) para rodar a suíte inteira a cada pull request; o programador roda localmente só os testes ao redor do que está mexendo. [A]
6. Adicione checagem de segurança automática no CI (ex.: Brakeman em Ruby). [A]
7. Use um ambiente de teste por pull request (review apps do Heroku) para QA testar isolado antes do merge. [A]
8. Antes de atualizar linguagem/framework/biblioteca, rode os testes; só suba se passarem. Atualize com regularidade para receber correções de segurança. [A]
9. "Compila, então funciona" é falso, mesmo em Java ou Rust: projetos como Firefox, React, Django, Laravel, VS Code, Tokio e Spring Boot têm milhares de testes. [A]
10. Projeto sem testes: escreva o primeiro teste hoje, na funcionalidade que você acabou de entregar; a cobertura cresce um teste por vez. Não discuta 100% de cobertura antes de ter 1%. [A]
11. Cuidado com mudanças irreversíveis (ex.: migração de schema de banco) que impedem reverter um deploy. [A] Escreva migrações reversíveis e em etapas compatíveis com a versão anterior. [C]
12. Escreva tarefas curtas, só com o necessário para a equipe entender; acrescente detalhe (protótipo de tela, exemplo de cálculo) só onde houver ambiguidade. Não exija descrever classes e métodos antes de codar. [A]
13. Detalhe só o curto prazo (1 a 2 meses); para o longo prazo, tenha só a direção. [A]
14. Meça a velocidade real da equipe (tarefas entregues por semana) e use-a para saber o que cabe; se não cabe, corte ou simplifique. Pular testes para caber vira dívida que cobra na semana seguinte. [A]
15. Não faça contas sofisticadas com estimativas (COCOMO, projeções); multiplicar chutes multiplica erros. [A]
16. Ordene o backlog por importância: se faltar tempo, o mais importante já foi feito. [A]
17. Quem resiste a trabalhar em equipe e entrega trabalho que outros precisam refazer deve sair; contratar mais gente não resolve. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Programador é arquiteto; o compilador é o pedreiro | O código-fonte é a planta | recorrente (#120) | Sim |
| Prova de conceito é seguro, não desperdício | 2 semanas evitam meses de caminho errado | 2022 | Sim |
| Sênior que é contra testes não é sênior | Regressão é dinheiro jogado fora | 2022 | Sim |
| Equipe sem testes entrega mais no começo e despenca; com testes entrega menos, mas estável | Exemplo de 6-9 → 1-2 tarefas por semana | 2022 | Sim (raciocínio, não dado medido) [D] |
| Medo de deploy na sexta só existe em equipe disfuncional | Com testes, CI e rollback fácil, deploy é rotina | 2022 | Sim, com ressalva de bom senso [C] |
| Heroku vale o preço pelos review apps e rollback | Economiza horas de desenvolvedor | 2022 | Recurso ainda útil; existem equivalentes (Vercel, Render previews) [C] |
| Estimativa nunca está certa ou errada | É ordem de grandeza | recorrente | Sim |
| User story no formato "eu, como usuário..." é opcional | Formalidade importa menos que clareza | 2022 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Git + GitHub/GitLab | Branches, pull/merge requests | Sempre | — | Qualquer | Atual |
| GitLab CI, CircleCI, Travis CI, Semaphore | Rodar testes a cada push | Sempre | — | Serviço | Atual (Travis perdeu espaço; GitHub Actions dominante [C]) |
| Jest (`yarn test`) | Testes em JavaScript | React, Tailwind | — | Node | Atual (Vitest é alternativa comum [C]) |
| RSpec | Testes em Ruby | Rails | — | — | Atual |
| PHPUnit (`composer exec phpunit`) | Testes em PHP | Laravel | — | — | Atual |
| `cargo test` | Testes em Rust | Sempre em Rust | — | — | Atual |
| Django `runtests.py` | Testes em Python | Django | — | — | Atual |
| Gradle (`gradlew build`) | Build + testes em Java | Spring Boot | — | JVM | Atual |
| Brakeman | Análise de segurança de código Ruby | No CI | — | Ruby | Atual |
| Heroku review apps | Ambiente por pull request | QA isolado | Se custo pesar | Nuvem | Atual, conferir preço |
| COCOMO | Fórmula de estimativa | — | Sempre, segundo ele | — | — |

## Receitas e comandos
- Fluxo mínimo: branch → código + testes → rebase com `main` → pull request → CI roda suíte + segurança → review app → revisão do sênior → QA → merge → staging → produção (com rollback disponível). [A]
- Rodar testes de projetos conhecidos: Firefox `mach test devtools/*`; React/Tailwind `yarn test`; VS Code `yarn smoketest`; Django `tests/runtests.py`; Laravel `composer exec phpunit`; Rust `cargo test`; Spring Boot `./gradlew build`. [A] (Comandos de 2022; podem ter mudado nos repositórios. [C])

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "React ou Vue?" e ninguém tiver experiência, ele faria uma prova de conceito curta de cada um antes de decidir. [A]
- Se o PM pedir uma correção de bug urgente, ele escreveria primeiro o teste que reproduz o bug. [A]
- Se o PM perguntar "quando fica pronto?", ele daria uma faixa ("2 a 4 dias", "entre 6 meses e 1 ano"), nunca uma data exata. [A]
- Se o PM pedir para pular testes para entregar esta semana, ele cortaria escopo em vez disso. [A]
- Se o PM quiser contratar mais gente porque a equipe só apaga incêndio, ele primeiro atacaria a falta de testes. [A]
- Se a LLM gerar código, ele exigiria testes passando antes de considerar pronto. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** provas de conceito com prazo fixo, teste para cada bug, CI obrigatório, estimativa como faixa, velocidade observada em vez de previsão.
- **Concordo em parte:** "nenhum PR sem testes". Bom padrão; para mudanças só de texto, estilo ou configuração trivial, revisão humana basta [C].
- **Concordo em parte:** "deploy na sexta é tranquilo". Tecnicamente sim com boa infraestrutura; em equipe pequena sem plantão, evitar mudanças arriscadas antes do fim de semana ainda é prudente [C].
- **Discordo / alternativa:** nenhuma de fundo. Em 2026, com LLM escrevendo código, a suíte de testes é a principal defesa contra regressões que o programador humano nem leu.

## Correções
| No original | Correto |
|---|---|
| Kent Beck "fez o primeiro jUnit, em Java" e lá nasceu o TDD | O primeiro framework xUnit de Beck foi o SUnit (Smalltalk); o JUnit é de Beck e Erich Gamma (1997). Beck popularizou o TDD com o Extreme Programming |
| "6 a 9 tarefas entregas" | entregues |

## Termos explicados para o PM
- **Regressão:** algo que funcionava e quebrou por causa de uma mudança nova.
- **Prova de conceito (PoC):** experimento curto para ver se uma ideia técnica funciona antes de apostar nela.
- **Pull request:** pedido para juntar uma mudança ao código principal, com revisão.
- **CI (integração contínua):** servidor que roda os testes automaticamente a cada mudança.
- **Bikeshedding:** gastar tempo discutindo detalhes fáceis em vez das decisões importantes.
- **Velocidade da equipe:** quantas tarefas a equipe costuma entregar por semana.
- **Rollback:** voltar para a versão anterior do sistema.

## Ligações
- [Akitando] #113 - Os 12 Fatores (as 4 regras: testes, integração, CI, deploy contínuo): https://akitaonrails.com/2022/01/29/akitando-113-a-forma-ideal-de-projetos-web-os-12-fatores/
- [Akitando] #120 - Discutindo Gestão (estimar × prever): https://akitaonrails.com/2022/06/13/akitando-120-discutindo-gestao/
- [Akitando] #119 - Aprendizado na Beira do Caos (protótipo descartável): https://akitaonrails.com/2022/05/30/akitando-119-rant-aprendizado-na-beira-do-caos-rated-r/
