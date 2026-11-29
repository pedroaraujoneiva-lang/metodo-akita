# Conversando com Hongli Lai e Ninh Bui (Phusion)

- **Fonte:** https://akitaonrails.com/2008/05/06/conversando-com-hongli-lai-e-ninh-bui-phusion/
- **Data:** 06/05/2008 · **Tipo:** entrevista
- **Situação em 2026:** Datado · o Passenger (ex-mod_rails) ainda existe e roda em Apache e Nginx, mas o padrão Rails hoje é Puma (Rails 8 com Kamal/Thruster); o Ruby Enterprise Edition morreu quando o GC amigável a copy-on-write entrou no Ruby 2.0.
- **Marcação:** [A] o Akita diz (ou o entrevistado, indicado) · [D] deduzido · [C] complemento seu

## Em uma frase
A Phusion criou o Passenger (mod_rails) para que o deploy de Rails fosse tão simples quanto subir um app PHP: um gerenciador de processos Ruby separados, que nascem sob demanda, morrem quando ociosos e usam "spawn servers" para iniciar rápido.

## Quando a LLM deve consultar este cartão
- Escolher como servir um app Rails/Rack em produção.
- Explicar ao PM por que deploy já foi o ponto fraco do Rails.
- Entender processos ociosos, tempo de inicialização e economia de memória.

## Regras práticas
1. Deploy deve ser tão simples quanto o resto do framework; se iniciantes não conseguem publicar, abandonam a tecnologia. [A, Phusion]
2. Não embuta o interpretador Ruby dentro do processo do servidor web (como o mod_ruby fazia): rode processos separados, que podem ser reiniciados sem derrubar os outros. [A, Phusion]
3. Processos ociosos podem ser desligados para devolver memória ao sistema; o custo é a primeira requisição lenta, resolvido com pré-carregamento do código (spawn/preload). [A, Phusion] (hoje: `preload_app!` no Puma [C])
4. Ferramentas de monitoramento (Monit) podem matar processos; o gerenciador recria quando necessário. [A, Phusion]
5. Produto bom não basta: marketing e divulgação decidem a adoção. [A, Phusion]
6. Copy-on-write: processos filhos compartilham memória do pai enquanto não escrevem nela; um GC que não "marca" todos os objetos preserva essa economia. [A, Phusion]

## Decisões e opiniões
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Passenger é igual ou mais rápido que cluster Mongrel | Testes próprios e independentes | 2008 | Histórico; Mongrel morreu [C] |
| Especialistas não viam o deploy como problema; iniciantes sim, e não podiam resolver | Descompasso de motivação | 2008 | Lição geral sobre produtos [D] |
| REE economiza em média 33% de memória | Testes com Typo | 2008 | Incorporado ao Ruby 2.0 [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Phusion Passenger (mod_rails) | Servir apps Ruby/Rack (e Node/Python) | Hospedagem com Apache/Nginx já existente | Quando o padrão do time é Puma + proxy/containers [C] | Unix: Linux, BSD, macOS (não Windows) | Ativo [C] |
| Ruby Enterprise Edition | Ruby com GC amigável a CoW | — | Sempre | Linux | Obsoleto [C] |
| Mongrel, Thin, Ebb, FastCGI, mod_ruby | Servidores Ruby antigos | — | Sempre | Unix | Obsoletos (Thin raro) [C] |
| Capistrano | Automação de deploy | — | — | Linux | Existe; Kamal no Rails 8 [C] |
| Monit, god | Monitorar processos | — | — | Linux | Hoje systemd/containers [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "por que publicar é tão difícil?", a resposta de 2008 seria Passenger; em 2026 a LLM deve propor o caminho padrão do Rails atual (Puma + Kamal, ou PaaS). [C]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** deploy simples como requisito de adoção; processos isolados.
- **Concordo em parte:** Passenger ainda é bom em servidores tradicionais, mas saiu do centro do ecossistema.
- **Discordo / alternativa:** para projeto novo, Puma em container ou PaaS (Render, Fly, Heroku) é mais comum. [C]

## Termos explicados para o PM
- **Copy-on-write (CoW):** dois processos dividem a mesma memória até um deles alterar algo; aí só a parte alterada é copiada.
- **Spawn:** criar um novo processo.
- **Hospedagem compartilhada:** vários clientes no mesmo servidor, como um prédio de apartamentos.

## Ligações
- "Conversando com Jamis Buck" (Capistrano); "Sua aplicação Rails está pronta para Produção?" (2016, mesmo lote).
