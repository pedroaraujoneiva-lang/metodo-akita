# Conversando com Dr. Nic

- **Fonte:** https://akitaonrails.com/2007/04/16/conversando-com-dr-nic/
- **Data:** 16/04/2007 · **Tipo:** entrevista
- **Situação em 2026:** Histórico · retrato da comunidade Rails de 2007 (plugins, RubyForge, polêmica Twitter); ferramentas citadas morreram, mas algumas ideias sobre open source e carreira seguem válidas.
- **Marcação:** [A] o Akita diz (ou o entrevistado, indicado) · [D] deduzido · [C] complemento seu

## Em uma frase
Dr. Nic Williams conta como saiu do .NET para Rails, defende tirar código do núcleo do Rails para gems/plugins, mostra que Rails consegue usar vários bancos e aconselha brasileiros a aprender inglês e cobrar por resultado.

## Quando a LLM deve consultar este cartão
- Discutir se um recurso deve estar no núcleo do framework ou numa biblioteca separada.
- App Rails que precisa falar com mais de um banco de dados.
- Contexto histórico da comunidade Rails.

## Regras práticas
1. Prefira núcleo enxuto e funcionalidades opcionais como gems; quanto mais no núcleo, mais pesado e mais difícil de manter. [A, Dr. Nic e Akita]
2. Para conectar a múltiplos bancos, existe solução; "Rails não faz X" costuma ser falso quando há gem ou poucas linhas de código. [A, Dr. Nic] (Rails 6+ tem suporte nativo a múltiplos bancos [C])
3. Ao publicar código reutilizável, empacote como gem com gerador/esqueleto padrão. [A, Dr. Nic] (hoje: `bundle gem` [C])
4. Para divulgar software, faça vídeos curtos (screencasts): o vídeo de 15 minutos foi parte do sucesso do Rails. [A, Dr. Nic]
5. Plugins que dependem de APIs internas instáveis do framework vão quebrar em atualizações. [A]

## Decisões e opiniões
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Fork só quando o projeto original parou (ex.: XFree86) [Akita] | Alternativas devem ser realmente diferentes | 2007 | Sim |
| Rails não dá APIs estáveis; plugins vão quebrar [Akita] | DHH não quer se amarrar | 2007 | Em parte: Rails hoje tem ciclo de deprecação previsível [C] |
| Clientes pagam por resultado e confiança, não linha de código [Dr. Nic] | — | 2007 | Sim |
| Brasileiro deve aprender inglês e cobrar como americano [Dr. Nic, Akita] | Mercado externo | 2007 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Magic Models, Composite Primary Keys, Magic Multi Connection | Plugins de Active Record | — | — | — | Obsoletos (CPK foi incorporado ao Rails 7.1 [C]) |
| newgem, hoe, RubyForge | Criar e publicar gems | — | Hoje | — | Obsoletos; use `bundle gem` e RubyGems.org [C] |
| ActiveScaffold, Streamlined, Hobo | Gerar telas administrativas | — | — | — | Obsoletos/nicho [C] |
| ERB, HAML | Templates | ERB é o padrão | — | Qualquer | Ativos |
| macOS | Máquina de desenvolvimento Rails | Dev Ruby na época | — | Mac | Ainda comum [C] |
| RadRails, TextMate | Editores | — | — | — | Superados (VS Code, RubyMine, Neovim) [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar se algo deve virar parte do produto principal ou um módulo separado, prefira módulo separado e opcional. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** núcleo enxuto, inglês, valor por resultado.
- **Concordo em parte:** "APIs instáveis" — o Rails amadureceu; atualizar ainda dá trabalho, mas há guias e deprecações.
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| ".NET + ISS" | IIS (servidor web da Microsoft) [C] |
| "Magic Multi Connection (MMS)" | sigla correta é MMC [C] |

## Termos explicados para o PM
- **Gem:** pacote de código Ruby reutilizável.
- **Fork:** cópia de um projeto que passa a seguir caminho próprio.
- **Master-slave (primário-réplica):** um banco recebe escritas e copia para outros que atendem leituras.

## Ligações
- Outras entrevistas "Conversando com..." deste lote.
