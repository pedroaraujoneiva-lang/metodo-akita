# [Heroku Tips] Problemas iniciais com Rails 4 no Heroku

- **Fonte:** https://akitaonrails.com/2013/09/11/heroku-tips-problemas-iniciais-com-rails-4-no-heroku/
- **Data:** 11/09/2013 · **Tipo:** tutorial
- **Situação em 2026:** Datado · `user-env-compile` e `rails_12factor` não são mais necessários (Rails 5+ já loga no STDOUT e serve estáticos); seguem úteis: não acessar banco durante `assets:precompile`, configuração por variáveis de ambiente e o roteiro de migração MySQL → PostgreSQL com dumps.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
No primeiro deploy de Rails 4 no Heroku, gems que tocavam o banco durante a pré-compilação de assets quebravam por falta de `DATABASE_URL`; o post mostra o contorno, a gem `rails_12factor` e como migrar dados de MySQL para PostgreSQL.

## Quando a LLM deve consultar este cartão
- Deploy falha em `assets:precompile` por falta de banco/variável.
- Migrar app de MySQL para PostgreSQL.
- Fazer dump/restore de PostgreSQL entre produção e local.

## Regras práticas
1. Configure o app por variáveis de ambiente (12-factor), não por arquivos com segredos no repositório. [A]
2. A inicialização usada em `assets:precompile` não deve depender de conexão com o banco; gems que fazem isso são bug. [A] (hoje: `SECRET_KEY_BASE_DUMMY=1` e build sem banco [C])
3. Antes de migrar de MySQL para PostgreSQL, procure SQL e funções exclusivas do MySQL; quem usa só Active Record padrão migra fácil. [A]
4. Depois de copiar dados para o PostgreSQL, ajuste as sequências de chave primária para o maior ID + 1. [A]
5. Teste com dump da produção num banco local antes de mexer em produção. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Heroku Postgres é ótima opção | — | 2013 | Sim |
| `user-env-compile` é paliativo, não o correto | Gems deveriam ser corrigidas | 2013 | Recurso foi descontinuado [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| dotenv-rails | Variáveis de ambiente em dev | Dev local | — | Qualquer | Ativo; Rails também tem credentials [C] |
| rails_12factor | Logs/estáticos no Heroku | — | Rails 5+ | Heroku | Obsoleto [C] |
| pg_dump / pg_restore | Backup e restauração | Sempre | — | Linux/macOS | Atual |
| Task rake de conversão MySQL→PG (gist) | Migrar dados | — | Hoje: pgloader [C] | — | — |

## Receitas e comandos
```bash
pg_dump -Fc --no-acl --no-owner -h localhost -U user my_db > mydb.dump
pg_restore --verbose --clean --no-acl --no-owner -h localhost -U user -d my_db mydb.dump
```
```sql
SELECT setval('users_id_seq', (SELECT COALESCE(MAX(id), 0) + 1 FROM users), false);  -- forma válida [C]
```

## Como o Akita decidiria (heurísticas)
- Mudar de MySQL para PostgreSQL é viável se o código usa só o ORM; meça o SQL específico primeiro. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** 12-factor, testar com dump, migração cuidadosa.
- **Concordo em parte:** os paliativos de Heroku não se aplicam mais.
- **Discordo / alternativa:** para migrar dados entre bancos, `pgloader` é a ferramenta usual hoje. [C]

## Correções
| No original | Correto |
|---|---|
| `ALTER SEQUENCE users_id_seq restart with (select max(id)+1 from users)` | O PostgreSQL não aceita subconsulta em `RESTART WITH`; use `SELECT setval(...)` [C] |

## Termos explicados para o PM
- **12-factor:** conjunto de boas práticas para apps na nuvem (configuração em variáveis de ambiente, logs no STDOUT etc.).
- **Dump:** cópia completa do banco em arquivo.
- **Sequence:** contador do banco que gera os próximos IDs.

## Ligações
- "[Heroku Tips] Enciclopédia do Heroku" (2012), "Checklist de Deploy do Rails 5.1 no Heroku" (2017), mesmo lote.
