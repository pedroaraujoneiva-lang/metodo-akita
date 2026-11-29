# SQLite + Kamal: Deploy de Rails sem Drama | Bastidores do The M.Akita Chronicles

- **Fonte:** https://akitaonrails.com/2026/02/20/sqlite-kamal-deploy-de-rails-sem-drama-bastidores-do-the-m-akita-chronicles/
- **Data:** 20/02/2026 · **Tipo:** tutorial técnico (série, parte 7)
- **Situação em 2026:** Atual · Rails 8 + SQLite + Solid Queue/Cache/Cable + Kamal é a pilha recomendada para app de servidor único.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Para a maioria dos apps (um servidor), Rails 8 com SQLite (banco, fila, cache, websocket) e deploy por Kamal num VPS de ~US$ 12/mês substitui Postgres + Redis + CI complexo, com SSL automático, zero downtime e backup por `VACUUM INTO`.

## Quando a LLM deve consultar este cartão
- Escolher banco e hospedagem para um app pequeno/médio.
- Configurar deploy de Rails.
- Fazer backup de SQLite.

## Regras práticas
1. Para app em um único servidor, use SQLite em produção (modo WAL) para banco, Solid Queue, Solid Cache e Solid Cable. [A]
2. Não use SQLite com vários servidores escrevendo no mesmo banco, datasets de centenas de GB ou necessidade de replicação/alta disponibilidade; aí vá de PostgreSQL. [A]
3. Guarde os bancos num volume Docker persistente (`storage/`); container é efêmero, dados não. [A]
4. Para dois serviços compartilharem arquivos no mesmo VPS, monte o mesmo volume nos dois. [A]
5. Kamal: um `deploy.yml`, build, push, SSH, migrations, troca sem downtime via kamal-proxy; vários apps no mesmo VPS roteados por hostname, SSL Let's Encrypt automático. [A]
6. Segredos em `.kamal/secrets` fora do Git, referenciados no `deploy.yml`. [A]
7. Backup de SQLite com `VACUUM INTO` (cópia atômica e consistente); nunca `cp`/`rsync` do arquivo em uso. Automatize com job horário e sincronize para outra máquina. [A]
8. Use o Dockerfile multi-stage gerado pelo Rails (imagem final sem compiladores). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| SQLite + Kamal "não é downgrade"; a maioria dos apps nunca precisou da complexidade | ~US$ 84 → US$ 12/mês | 2026 | Sim |
| Latência de leitura em microssegundos (disco local) | Sem rede | 2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| SQLite (WAL) | Banco | Servidor único | Multi-servidor, HA | Rails 8 | Atual |
| Solid Queue/Cache/Cable | Fila, cache, websocket no banco | Rails 8 | Altíssimo volume | — | Atual |
| Kamal + kamal-proxy | Deploy com Docker via SSH | VPS | Quem já tem Kubernetes | Linux | Atual |
| PostgreSQL | Banco | Escala horizontal, HA | App simples | — | Atual |

## Receitas e comandos
```sql
VACUUM INTO '/rails/content/backups/app.sqlite3';
```
```bash
kamal setup   # primeira vez
kamal deploy
```

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um app novo sem requisitos de escala, ele iria de Rails 8 + SQLite + Kamal num VPS. [D]
- Se aparecer necessidade de vários servidores de escrita, migraria para PostgreSQL. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** escolha certa para servidor único.
- **Atenção [C]:** backup no mesmo servidor não é backup; ele sincroniza para máquina local, faça o mesmo (ou envie a um storage externo).

## Termos explicados para o PM
- **VPS:** servidor virtual alugado.
- **WAL:** modo do SQLite que permite ler enquanto escreve.
- **Zero downtime:** atualizar sem o site sair do ar.
- **Volume:** pasta persistente fora do container.

## Ligações
- Jobs Assíncronos que sobrevivem ao Caos · https://akitaonrails.com/2026/02/19/jobs-asssincronos-que-sobrevivem-ao-caos-bastidores-do-the-m-akita-chronicles/
- Testes de Integração em MonoRepo · https://akitaonrails.com/2026/02/20/testes-de-integracao-em-monorepo-bastidores-do-the-m-akita-chronicles/
