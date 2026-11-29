# Parem de inventar desculpas e façam mais deploy! Com a IA, a premissa mudou. Entendam.

- **Fonte:** https://akitaonrails.com/2026/09/22/parem-de-inventar-desculpas-e-facam-mais-deploy-a-premissa-mudou/
- **Data:** 22/09/2026 · **Tipo:** ensaio (processo de entrega com IA)
- **Situação em 2026:** Atual · é a posição dele sobre deploy contínuo na era dos agentes, com ressalvas explícitas.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Com agentes, corrigir ficou rápido e barato; então, tendo a engenharia básica (testes, CI, revisão automática, feature flag, staging, rollback, observabilidade), faça deploy pequeno e frequente em vez de segurar código em revisão manual linha a linha, exceto onde o dano é irreversível (pagamentos, saúde, migrations destrutivas, bibliotecas públicas, lojas de app).

## Quando a LLM deve consultar este cartão
- Decidir quando subir uma mudança do projeto do PM para produção.
- Montar pipeline de CI/CD e deploy.
- Mudanças em banco de dados (migrations) e em pagamentos/dados sensíveis.
- PM quer "revisar tudo antes de publicar" ou tem medo de publicar.

## Regras práticas
1. Faça uma revisão mínima com o LLM (80/20) e suba; se quebrar, reverta (git, containers). Código parado não melhora; só código usado revela o que precisa melhorar. [A]
2. Se não dá para reverter rápido, a infraestrutura é o problema: corrija antes de acelerar. [A]
3. Ambiente mínimo obrigatório: testes unitários; testes de cenário/integração (concorrência, falha parcial, conflito, processo morrendo no meio); CI em toda mudança, nas plataformas que você publica; revisão automática hostil antes do merge (pr-audit); feature flags; staging de verdade; rollback rápido; observabilidade. [A]
4. Onde o dano sai do sistema (pagamento, dinheiro, saúde, segurança física), endureça a régua: testes de cenário pesados, mais de uma trava por modo de falha. A régua é do domínio, não de quem escreveu o código (humano ou IA). [A]
5. Migrations: use expand-contract (adicione o novo formato sem remover o velho, espere consumidores migrarem, depois remova). `git revert` não desfaz dado movido. [A]
6. Bibliotecas públicas: semver como gate (breaking = major), porque quem sofre é quem depende de você. [A]
7. Peça ao agente para auditar feature flags mortas e gerar o PR de limpeza. [A]
8. Publicar deve custar um comando (`git push`, um comando de barra); se exige mais, há etapa manual demais. [A]
9. Um push de tag deve buildar e publicar para todas as plataformas (Linux, macOS, Windows, Docker multi-arch, AUR, Android assinado via secrets) e juntar num único Release. [A]
10. Cuidado com releases criadas como rascunho (travam automação seguinte) e com eventos suprimidos quando o próprio token do robô cria a release (dispare a próxima etapa via `workflow_dispatch`). [A]
11. Meça antes de assumir: VM Windows local ficou mais lenta que o runner do GitHub numa suíte dominada por disco. [A]
12. O que mantém a qualidade é gente real usando e reportando; sem uso real, a revisão automática só confirma suas próprias suposições. [A]
13. Se revisar e publicar demora mais que desenvolver, "você é o gargalo". [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| LLM de fronteira erra menos que a maioria dos devs humanos | experiência com 1,6 mi de linhas; quando erra, o erro costuma ser de quem dirigiu | set/2026 | Opinião dele |
| Só engenheiro de software de verdade tira software de produção de um agente | precisa decompor, validar, reconhecer pedido mal formulado | — | Sim |
| Deploy frequente reduz falha | XP (1997/99), Manifesto Ágil (2001), Continuous Delivery, DORA | décadas | Sim |
| Evidência dele vem de projetos onde é o único dono | não prova o mesmo ritmo em empresa grande com Jurídico/Compliance | ressalva dele | Sim |
| Revisão automática resolve ~99% do trabalho de revisão | estimativa dele; não pega duplicação entre PRs | — | Estimativa |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| GitHub Actions | CI/CD multiplataforma | Sempre | — | Runners Linux/macOS/Windows | Atual |
| Netlify | Hospedar landing pages (deploy por git push) | Sites estáticos | — | — | Atual (não é recomendação, é o que ele tinha) |
| Feature flags | Limitar raio de impacto | Mudanças arriscadas | — | — | Atual |
| Docker multi-arch, AUR, crates.io, Scoop | Distribuição | Ferramentas | — | — | Atual |
| dockur/windows | VM Windows em container | Iteração pontual | Suíte inteira (I/O lento) | Linux | Atual |
| Bot de Discord | Publicar podcast com comando de barra | Automação pessoal | — | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "posso publicar essa mudança?", com testes verdes, CI e rollback, ele publicaria já. [A]
- Se a mudança mexe em pagamento ou apaga coluna, ele exigiria testes de cenário, travas duplas e migration expand-contract. [A]
- Se publicar dá trabalho manual, ele automatizaria antes da próxima entrega. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a lista de pré-requisitos e as ressalvas (dano irreversível, banco, bibliotecas, lojas).
- **Concordo em parte:** "LLM erra menos que humanos" é anedótico (ele admite); o argumento se sustenta mesmo sem isso, pelo custo de correção.
- **Discordo / alternativa:** nada.

## Termos explicados para o PM
- **Deploy:** colocar a versão nova no ar.
- **Rollback / reverter:** voltar para a versão anterior.
- **Feature flag:** interruptor no código para ligar uma funcionalidade só para alguns usuários.
- **Staging:** ambiente de teste igual ao de produção.
- **Expand-contract:** mudar o banco em duas etapas para não quebrar quem ainda usa o formato antigo.
- **DORA:** pesquisa anual que mede desempenho de times de software.
- **Observabilidade:** logs, métricas e alertas para saber o que está acontecendo.

## Ligações
- Cartões 2026-09-17 (skills), 2026-07-11 (precauções), 2026-06-24 (processo com LLM).
