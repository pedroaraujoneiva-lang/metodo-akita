# Testes de Integração em MonoRepo | Bastidores do The M.Akita Chronicles

- **Fonte:** https://akitaonrails.com/2026/02/20/testes-de-integracao-em-monorepo-bastidores-do-the-m-akita-chronicles/
- **Data:** 20/02/2026 · **Tipo:** tutorial técnico (série, parte 8)
- **Situação em 2026:** Atual · estratégia de testes em camadas para sistemas com IA e várias apps.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Testes unitários provam as peças; só um pipeline de integração com dados reais (cópia de produção), APIs reais, jobs inline, cache de LLM, validação estrutural (preflight), relatório de custo e preview visual prova que o sistema funciona; vários bugs reais só apareceram assim.

## Quando a LLM deve consultar este cartão
- Montar a estratégia de testes de um projeto (principalmente com IA ou várias partes trocando arquivos).
- Testar código que chama LLM sem gastar demais.
- Decidir o que roda no CI e o que roda antes de deploy.

## Regras práticas
1. Hierarquia: unitários (rápidos, grátis) → CI (lint, auditoria de dependências, Brakeman, testes) → integração com dados reais (minutos, custa) → preview visual manual. Cada camada pega bugs diferentes. [A]
2. Isolamento paranoico nos unitários: diretório por worker e por teste, restaurado no teardown; o diretório de teste nunca pode apontar para dados reais (um `rm_rf` já apagou prompts de produção). [A]
3. Crie um ambiente "integration": jobs inline (síncronos), e-mails gravados em arquivo em vez de enviados, APIs reais. [A]
4. Cache de chamadas de LLM só no ambiente de integração (TTL 1 dia, `FORCE=1` para regenerar): LLM não é determinístico e custa; sem cache, iterar prompts fica inviável. [A]
5. Teste com dados reais: limpe o gerado, sincronize de produção (rsync), rode o pipeline; dados de teste são "limpos demais". Limpe antes de sincronizar, não depois. [A]
6. Rode o pipeline em ondas respeitando dependências e em paralelo como em produção (cada thread com sua conexão de banco). [A]
7. Preflight: verifique estrutura (arquivo existe, quantidade mínima de itens, marcadores obrigatórios); "rodou sem exceção" não é "está correto"; todo erro de LLM que ele encontrou o preflight pegou. [A]
8. Todo pipeline com LLM reporta tokens e custo por job; prompt que custa 3x mais é bug de performance. [A]
9. Contrato implícito entre apps (formato de arquivos) só é verificado pelo teste de integração; código copiado entre apps diverge. [A]
10. Gere preview HTML (claro e escuro) e olhe antes de enviar; bugs visuais nenhum teste pega. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Sem o pipeline de integração teria enviado ao menos 3 newsletters quebradas | Feed que virou Atom, thumbnails 404, rate limit silencioso | 2026 | Sim |
| "Mocka tudo e você tem 100% de coverage e zero de confiança" | — | 2026 | Sim |
| Integração (dependente de dados) ≠ staging (dependente de ambiente) | — | 2026 | Sim |

## Bugs que só dados reais revelaram (exemplos)
- Títulos em japonês viravam slug igual e colidiam (`parameterize` remove não-ASCII).
- Feed mudou de RSS para Atom; parser retornou zero itens.
- API financeira devolvia 429 depois do 5º pedido.
- URL de imagem com 200 mas corpo HTML (página de erro de CDN).
- Registros antigos com campo `null` quebravam ordenação.

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Minitest `parallelize` | Testes paralelos | Suites grandes | — | Rails | Atual |
| `bin/ci` (rubocop, bundler-audit, brakeman) | CI local | Todo commit | — | Rails 8 | Atual |
| Active Job `:inline`, Action Mailer `:file` | Ambiente de integração | — | Produção | Rails | Atual |
| rsync | Copiar dados de produção | Integração | Dados pessoais sem cuidado [C] | Linux | Atual |

## Receitas e comandos
```bash
bin/rails integration:clean
rsync -avz --delete production:/path/content/ ../content/
RAILS_ENV=integration bin/rails integration:pipeline
FILE=../content/newsletters/2026-02-16.md bin/rails newsletter:preview
```

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "os testes passam, posso publicar?", ele perguntaria se o sistema foi exercitado com dados reais de ponta a ponta. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a hierarquia e o cache de LLM.
- **Atenção [C]:** copiar dados de produção para a máquina local exige cuidado com dados pessoais (LGPD): anonimize ou proteja a cópia.

## Termos explicados para o PM
- **Teste de integração:** testa várias partes juntas, como no uso real.
- **Mock:** imitação de uma dependência em teste.
- **Preflight:** checagem antes de "decolar".
- **Monorepo:** vários projetos no mesmo repositório.

## Ligações
- Vibe Code: Do Zero à Produção em 6 Dias · https://akitaonrails.com/2026/02/16/vibe-code-do-zero-a-producao-em-6-dias-the-m-akita-chronicles/
- Discord como Admin Panel · https://akitaonrails.com/2026/02/20/discord-como-admin-panel-bastidores-do-the-m-akita-chronicles/
