# Hackeando o Mattermost Team Edition

- **Fonte:** https://akitaonrails.com/2016/08/12/hackeando-o-mattermost-team-edition/
- **Data:** 12/08/2016 · **Tipo:** tutorial curto
- **Situação em 2026:** Datado · o esquema de tabelas do Mattermost e suas permissões mudaram (versões novas da Team Edition já têm controle de quem apaga canais [C, conferir]); a técnica (trigger no banco para impor regra sem fork) segue válida.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Para impedir que usuários apaguem grupos privados no Mattermost gratuito sem manter um fork, o Akita usou um trigger PostgreSQL na tabela de auditoria que "desapaga" o canal na hora, exceto para o administrador.

## Quando a LLM deve consultar este cartão
- Precisar mudar o comportamento de um software de terceiros sem alterar o código.
- Usar triggers de banco de dados.
- Avaliar se uma permissão "só no plano pago" é necessária em time pequeno.

## Regras práticas
1. Antes de forkar um projeto para mudar um comportamento, procure um ponto de extensão fora do código (dados de auditoria, banco, configuração): fork exige manutenção eterna. [A]
2. Exclusão lógica (marcar `deleteat`) permite restaurar dados; aproveite isso. [A]
3. Trigger no banco pode impor regra de negócio transversal (aqui: reverter exclusões de não-admins). [A] Cuidado: regra escondida no banco é difícil de descobrir e pode quebrar em upgrades do esquema; documente. [C]
4. Permissões básicas importam mesmo em time pequeno com usuários externos. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Discorda de que só empresas de 10 mil usuários precisam de controle de exclusão | Um usuário mal-humorado atrapalha todos | 2016 | Sim |
| Mattermost tem código melhor (Go, testes) que Rocket.chat | — | 2016 | Coerente com o post seguinte |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Mattermost Team Edition | Chat open source em Go | Auto-hospedar | — | Linux | Atual |
| PostgreSQL triggers (PL/pgSQL) | Reagir a INSERT/UPDATE | Regras transversais, auditoria | Lógica de negócio central do seu app (prefira o código) [C] | Qualquer | Atual |

## Receitas e comandos
```sql
-- resumo: AFTER INSERT ON audits; se a ação é '/channels/<id>/delete'
-- e o usuário não é system_admin, faz UPDATE channels SET deleteat = 0
CREATE TRIGGER undelete_channel AFTER INSERT ON audits
  FOR EACH ROW EXECUTE PROCEDURE undelete_channel();
```
Restauração manual: `update channels set deleteat = 0;` [A] (código completo no post; depende do esquema de 2016)

## Como o Akita decidiria (heurísticas)
- Se faltar um recurso num open source, ele tentaria um hack externo antes de manter fork. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** evitar fork; aproveitar exclusão lógica.
- **Concordo em parte:** trigger como "hack" funciona, mas é frágil a upgrades; para um produto seu, coloque a regra na aplicação e teste.

## Termos explicados para o PM
- **Trigger:** gatilho no banco que executa uma ação automaticamente quando algo acontece numa tabela.
- **Exclusão lógica (soft delete):** marcar como apagado sem apagar de fato.
- **Fork mantido:** cópia própria do projeto que você precisa atualizar sozinho a cada versão.

## Ligações
- Moving away from Slack into Rocket.chat. Good Enough. · https://akitaonrails.com/2016/08/09/moving-away-from-slack-into-rocket-chat-good-enough/
- Escolhendo MatterMost no lugar de Rocket.chat e Slack · https://akitaonrails.com/2016/08/13/escolhendo-mattermost-no-lugar-de-rocket-chat-e-slack/
