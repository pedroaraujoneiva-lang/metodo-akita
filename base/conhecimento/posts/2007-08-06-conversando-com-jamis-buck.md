# Conversando com Jamis Buck

- **Fonte:** https://akitaonrails.com/2007/08/06/conversando-com-jamis-buck/
- **Data:** 06/08/2007 · **Tipo:** entrevista
- **Situação em 2026:** Histórico · origem do Capistrano e bastidores da 37signals; lições sobre deploy multi-servidor, migração de charset e design patterns em Ruby ainda úteis.
- **Marcação:** [A] o Akita diz (ou o entrevistado, indicado) · [D] deduzido · [C] complemento seu

## Em uma frase
Jamis Buck conta como o Capistrano nasceu da necessidade de fazer deploy em vários servidores na 37signals, a lição de uma migração UTF-8 que derrubou o Basecamp por 72 horas, e por que injeção de dependência não é necessária em Ruby.

## Quando a LLM deve consultar este cartão
- Planejar migração de codificação de caracteres (ex.: para UTF-8) num banco com dados reais.
- Escolher ferramenta de deploy para servidores Linux.
- Decidir se usa padrões de projeto vindos do Java (injeção de dependência) em Ruby.

## Regras práticas
1. Ao migrar charset/codificação, teste com dados reais em vários alfabetos não latinos (russo, japonês) e confira os dados depois da migração, não só antes. [A, Buck]
2. Mesmo com boa preparação, algo dá errado em migração: tenha plano de volta (rollback) e backup. [A base, Buck · D plano]
3. Quando o deploy passa de um servidor para vários, automatize com uma ferramenta que rode comandos em todos ao mesmo tempo. [A, Buck] (hoje: Kamal, Ansible, containers [C])
4. Ferramentas de deploy como Capistrano pressupõem servidor POSIX (Linux/Unix); deploy para Windows não é suportado. [A, Buck]
5. Design patterns são vocabulário útil, mas alguns (injeção de dependência) são desnecessários em Ruby, embora salvem vidas em Java. [A, Buck]

## Decisões e opiniões
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Getting Real descreve exatamente como a 37signals trabalha [Buck] | — | 2007 | Histórico |
| Trabalho remoto funciona bem para a 37signals [Buck] | Equipe distribuída | 2007 | Sim (mais ainda pós-2020) [C] |
| Crescimento traz gente sem paixão que dilui a comunidade [Buck] | Aprender por currículo | 2007 | Sim |
| DHH não é arrogante, é direto e quase sempre certo [Buck] | — | 2007 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Capistrano (ex-SwitchTower) | Deploy em vários servidores via SSH | Servidores Linux tradicionais | Destino Windows; ambientes de containers [C] | Origem: qualquer; destino: POSIX | Ainda existe; Rails 8 adota Kamal [C] |
| Net::SSH, Net::SFTP, Net::SCP | SSH em Ruby | Automação | — | Qualquer | Ativos [C] |
| sqlite-ruby / sqlite3 | SQLite em Ruby | Apps pequenos, testes | — | Qualquer | SQLite é padrão no Rails 8 até em produção [C] |
| TextMate, Firebug, Parallels (testar IE) | Ferramentas de dev em Mac | — | — | macOS | Superadas [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir migração de dados de texto, a LLM deve propor teste com amostras multilíngues e verificação pós-migração. [D]
- Em Ruby, prefira código simples a frameworks de injeção de dependência. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** lições de migração e de automação de deploy.
- **Concordo em parte:** Capistrano perdeu espaço para containers e Kamal.
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| "carta e desistência" | carta de "cease and desist" (notificação para parar de usar a marca) [C] |

## Termos explicados para o PM
- **Deploy:** colocar uma nova versão do sistema no ar.
- **POSIX:** padrão de sistemas tipo Unix (Linux, macOS).
- **Injeção de dependência:** técnica de passar as peças que um objeto usa em vez de ele criá-las.
- **Charset/codificação:** tabela que diz como letras viram bytes (UTF-8 cobre todas as línguas).

## Ligações
- "Conversando com Carl Youngblood"; "Conversando com Ola Bini" (mesmo lote).
