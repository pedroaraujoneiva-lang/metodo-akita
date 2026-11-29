# Portando 10 Mil Linhas de Python pra Crystal com Claude: easy-subtitle

- **Fonte:** https://akitaonrails.com/2026/03/07/portando-10-mil-linhas-de-python-pra-crystal-com-claude-easy-subtitle/
- **Data:** 07/03/2026 · **Tipo:** post (experimento de port com agente)
- **Situação em 2026:** Atual · mostra que portar com agente ficou barato; a mudança de opinião sobre reescritas vale em 2026.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Com Claude, ele portou o Subservient (10.220 linhas de Python, sem testes) para Crystal em menos de 40 minutos: 2.516 linhas em 42 arquivos, 76 testes, binário de ~6 MB; e admitiu que, com custo tão baixo, portar deixou de ser "vaidade".

## Quando a LLM deve consultar este cartão
- O PM quer reaproveitar um projeto open source, mas a instalação/dependências atrapalham.
- Decidir se vale reescrever um sistema em outra linguagem.
- Pedir a um agente que porte código: como instruir.

## Regras práticas
1. Ao pedir um port a um agente, não peça tradução arquivo por arquivo: peça que ele clone e analise o projeto, explique suas decisões de design e peça "feature-parity com testes". [A]
2. Diga ao agente as trocas de arquitetura que você quer antes: aqui, alass (binário Rust) no lugar de ffsubsync (Python + numpy), subcomandos CLI no lugar de menus, YAML no lugar de INI. [A]
3. Aproveite o port para separar responsabilidades em módulos pequenos (maior arquivo: 144 linhas vs 2.726 no original). [A]
4. Inclua um comando `doctor` que valida config, credenciais e dependências externas e diz como instalar o que falta, por sistema operacional. [A]
5. Trave dependências (lockfile) para builds reproduzíveis. [A]
6. Respeite rate limit de APIs no cliente (500 ms no OpenSubtitles, com mutex). [A]
7. Reescrever "porque sim" continua sendo desperdício; mas quando o custo cai para menos de uma hora e há ganho concreto (binário sem runtime, testes), a conta muda. [A]
8. Mantenha a licença do original (GPL-3.0 aqui). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Portar só por fetiche de linguagem é perda de tempo | Reescritas que não entregam valor | posição antiga dele | Sim, em parte |
| Com agentes, a equação de portar mudou | 40 min para port com testes | mar/2026 | Sim |
| Diferença de linhas não é mérito só da linguagem | Original era monolítico e duplicado | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Crystal (fibers + channels) | CLI estática, concorrência simples | Ver cartão easy-ffmpeg | — | Linux, macOS | Atual |
| alass | Sincronizar legendas (Rust, standalone) | Evitar dependências Python | — | Todos | Atual |
| ffsubsync | Sincronização (Python) | — | Em servidor headless sem Python | — | Atual |
| mkvmerge/mkvextract | Extrair e remuxar trilhas MKV | — | — | Todos | Atual |
| OpenSubtitles API | Baixar legendas | — | — | REST | Atual |
| Homebrew tap | Distribuir binário | macOS/Linux | — | — | Atual |

## Receitas e comandos
- `easy-subtitle init | extract | download -l en,pt | sync | run | clean | scan --json | hash | doctor`. [A]
- Smart sync: um `spawn` por candidato, resultados por `Channel`, escolhe o aceito de menor offset. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM quiser usar uma ferramenta Python difícil de instalar no servidor, ele consideraria portar para binário estático com o agente. [D]
- Se o PM propuser reescrever um sistema grande só porque a linguagem é "melhor", ele perguntaria qual ganho concreto existe. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a forma de instruir o port; o comando doctor.
- **Concordo em parte:** "40 minutos" mede o tempo do agente, não a validação em uso real; um port feature-parity precisa ser testado com casos reais do original. [C]
- **Discordo / alternativa:** em sistema de empresa, um port também transfere o custo de manutenção para a nova linguagem e para quem conhece ela. [C]

## Termos explicados para o PM
- **Port:** reescrever um programa em outra linguagem mantendo o que ele faz.
- **Feature-parity:** a nova versão faz tudo o que a antiga fazia.
- **Lockfile:** arquivo que fixa as versões exatas das bibliotecas.
- **Rate limit:** limite de quantas requisições por tempo um serviço aceita.

## Ligações
- easy-ffmpeg (por que Crystal): https://akitaonrails.com/2026/03/07/crystal-e-um-wrapper-inteligente-pro-ffmpeg-feito-em-3-horas-easy-ffmpeg/
