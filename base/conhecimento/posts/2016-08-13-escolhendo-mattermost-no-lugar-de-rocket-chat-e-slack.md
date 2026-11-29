# Escolhendo MatterMost no lugar de Rocket.chat e Slack

- **Fonte:** https://akitaonrails.com/2016/08/13/escolhendo-mattermost-no-lugar-de-rocket-chat-e-slack/
- **Data:** 13/08/2016 · **Tipo:** post técnico (decisão + instalação + hack)
- **Situação em 2026:** Datado nas versões (Mattermost 3.3, Go 1.6 com GOPATH, Docker Toolbox) e Atemporal nos critérios de escolha (desempenho percebido pelo usuário, testes, arquitetura limpa, manutenção). O catálogo marcou "Pessoal"; é técnico.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Depois de dias no Rocket.chat, o Akita voltou atrás e escolheu o Mattermost: interface rápida, código bem estruturado (Go + React) com testes e infraestrutura simples (PostgreSQL), contornando a única falta com trigger e um hack na UI.

## Quando a LLM deve consultar este cartão
- Escolher entre duas ferramentas open source parecidas.
- Instalar e atualizar um binário em servidor com rollback simples.
- Mudar de decisão técnica depois de testar com usuários reais.
- Configurar ambiente Go (ou similar) para contribuir com um projeto.

## Regras práticas
1. Lentidão percebida pelos usuários é "show-stopper", acima de funcionalidades; teste com o time real antes de decidir. [A]
2. Revertê-la é aceitável: se a escolha se mostrou errada em dias, mude de novo, explicando ao time o porquê. [A]
3. Prefira projetos com arquitetura clara (API + front separado), testes e automação de build (Makefile, Docker). [A]
4. Infraestrutura mais simples pesa: Rocket.chat exige 3 máquinas de MongoDB; Mattermost roda com PostgreSQL. [A]
5. Instale versões em diretórios separados com symlink para a ativa e mantenha config e dados fora da pasta da versão: upgrade e rollback viram troca de symlink. [A]
6. Arquivos enviados: storage externo (S3) ou volume que sobreviva à VM, nunca dentro da pasta do app. [A]
7. Hack rápido é só para uso próprio; para contribuir, crie configuração, testes e siga o guia do projeto. [A]
8. Time pequeno sem quem mantenha a instalação deve pagar o plano/suporte. [A]
9. Mantenha cópias offline de tudo que importa (e-mails, repositórios, issues): perder conhecimento é o pior. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Mattermost é a melhor escolha (acabamento, UI, código, engenharia) | Comparação prática | 2016 | Mattermost segue forte em auto-hospedagem [C] |
| Rocket.chat tem cliente pesado demais | CPU alta, UI lenta | 2016 | Pode ter mudado; reavaliar [C] |
| Slack é o produto mais elegante | — | 2016 | Sim |
| Migrou do GitHub para GitLab próprio para guardar histórico de PRs/issues | Controle dos dados | 2016 | Escolha pessoal; GitHub tem export [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Mattermost (Go + React + PostgreSQL/MySQL) | Chat auto-hospedado | Times com ops; exigência de dados | Time sem quem mantenha (pague) | Linux, Docker | Atual |
| Rocket.chat (Meteor + MongoDB) | Chat auto-hospedado | Se não houver alternativa | — | Linux | Atual |
| Docker / docker-compose / docker-machine / boot2docker | Dev e deploy | Instalação recomendada (Docker) | — | Mac/Linux | docker-machine e boot2docker extintos; Docker Desktop/OrbStack [C] |
| Go 1.6 (GOPATH) | Compilar Mattermost | — | — | — | Go modules (desde 1.11) dispensam GOPATH [C] |
| Hubot | Bot de chat | Integrações | — | Node | Pouco usado hoje [C] |
| GitLab (auto-hospedado) | Git + CI | Controle de dados | — | Linux | Atual |
| Drobo RAID-5 + HDs externos | Backup local | — | — | — | Drobo faliu em 2023 [C] |

## Receitas e comandos
```bash
sudo service mattermost stop
tar xvfz mattermost-team-x.y.z-linux-amd64.tar.gz
mv mattermost mattermost-team-x.y.z-linux-amd64
ln -s mattermost-team-x.y.z-linux-amd64 mattermost
ln -s ~/config.json mattermost/config/config.json
ln -s ~/data mattermost/data
sudo service mattermost start
```
(estrutura de 2016; a Docker é a opção que ele chama de melhor) [A]

## Como o Akita decidiria (heurísticas)
- Entre duas ferramentas equivalentes, ele escolheria a de código testado e UI responsiva, mesmo exigindo um hack. [A]
- Se o time reclama de lentidão, ele trata como bloqueante. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** critérios de escolha e padrão de deploy com symlink (é o que Capistrano faz).
- **Concordo em parte:** tanto esforço para economizar com chat raramente compensa para um PM sem time de ops.

## Termos explicados para o PM
- **Symlink de versão:** um "atalho" que aponta para a versão em uso; trocar o atalho troca a versão.
- **Show-stopper:** problema que impede a adoção.
- **GOPATH:** pasta obrigatória de projetos Go antigos; hoje desnecessária.

## Ligações
- Moving away from Slack into Rocket.chat. Good Enough. · https://akitaonrails.com/2016/08/09/moving-away-from-slack-into-rocket-chat-good-enough/
- Hackeando o Mattermost Team Edition · https://akitaonrails.com/2016/08/12/hackeando-o-mattermost-team-edition/
