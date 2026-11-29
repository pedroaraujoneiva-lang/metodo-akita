# Crystal e um wrapper inteligente pro FFmpeg feito em 3 horas | easy-ffmpeg

- **Fonte:** https://akitaonrails.com/2026/03/07/crystal-e-um-wrapper-inteligente-pro-ffmpeg-feito-em-3-horas-easy-ffmpeg/
- **Data:** 07/03/2026 · **Tipo:** post (projeto com vibe coding + opinião sobre linguagens)
- **Situação em 2026:** Atual · ferramenta e argumento Crystal vs Go vs Rust para CLIs seguem válidos.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Em 3 horas (10 commits) ele fez em Crystal uma CLI que esconde as flags do FFmpeg atrás de presets, decide sozinha o que copiar e o que recodificar, e sai como binário estático de ~6 MB para Linux e macOS.

## Quando a LLM deve consultar este cartão
- Escolher linguagem para uma CLI (ferramenta de linha de comando) distribuível como binário único.
- Construir um "wrapper" amigável em cima de uma ferramenta poderosa e difícil (FFmpeg, ImageMagick, git).
- Configurar CI que gera binários para várias plataformas.

## Regras práticas
1. Para CLI que precisa ser um binário estático sem dependências, Crystal é boa escolha: sintaxe de Ruby, tipos inferidos, fibers/channels, binário nativo. [A]
2. Rust para código de sistemas (kernel, driver, banco de dados); para CLI comum é exagero, porque se briga com o borrow checker sem ganho. [A]
3. Go entrega o mesmo tipo de binário, mas é verboso (`if err != nil` em toda parte); ele prefere a expressividade de Crystal. [A]
4. Um wrapper bom analisa a entrada antes de agir (ffprobe), copia o que já é compatível (rápido, sem perda) e só transcodifica o necessário. [A]
5. Ofereça `--dry-run` que mostra o comando exato que seria executado: o usuário aprende e confia. [A]
6. Sem argumentos num terminal interativo, abra um modo TUI com busca fuzzy e menus; com argumentos, seja scriptável. [A]
7. Distribua com GitHub Actions gerando binários (Linux x86_64/arm64, macOS arm64) e instalador por `curl | sh`. [A] Para Linux, binário estático com musl via Docker Alpine. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Crystal é perfeito para CLIs estáticas | Ergonomia de Ruby + binário nativo | mar/2026, após anos sem usar | Sim (ecossistema pequeno, ver crítica) |
| Rust é overkill para CLI | Borrow checker sem benefício | — | Opinião; discutível |
| Go é verboso demais | Falta expressividade, generics tardios | — | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| FFmpeg / ffprobe | Converter e analisar vídeo | Sempre que mexer com mídia | — | Linux, macOS, Windows | Atual |
| Crystal | CLI compilada | Binário estático, time Ruby | Quando precisa de ecossistema grande de libs | Linux, macOS (Windows limitado) [C] | Atual |
| Go | CLI/serviços compilados | Times grandes, ecossistema amplo | — | Todos | Atual |
| Rust | Código de sistemas | Ownership importa | CLIs simples (opinião dele) | Todos | Atual |
| GitHub Actions | CI e release multiplataforma | Projetos open source | — | — | Atual |

## Receitas e comandos
- Web: `ffmpeg -i in.mkv -c:v libx264 -crf 23 -preset medium -profile:v high -level 4.1 -c:a aac -b:a 128k -movflags +faststart out.mp4` (faststart move o moov atom pro início, permitindo streaming). [A]
- GIF com paleta: `ffmpeg -framerate 10 -i frame_%04d.png -vf "split[s0][s1];[s0]palettegen[p];[s1][p]paletteuse" out.gif`. [A]
- easy-ffmpeg: `easy-ffmpeg in.mkv mp4 --web | --mobile | --compress (H.265 CRF 28) | --streaming (H.265 CRF 18)`; `--start/--end/--duration`, `--scale hd`, `--aspect tiktok --crop`, `--dry-run`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir uma ferramenta de terminal para uso interno, ele faria um binário único (Crystal ou Go) em vez de script Python com dependências. [D]
- Se a ferramenta-base for poderosa e confusa, ele faria um wrapper com presets e dry-run, não reimplementaria. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** wrapper + dry-run; binário estático para distribuição.
- **Concordo em parte:** Crystal. Ótima linguagem, mas comunidade e bibliotecas pequenas; para um projeto que outras pessoas vão manter, Go tem mais gente e mais suporte em LLMs. [C]
- **Discordo / alternativa:** `curl | sh` é prático mas exige confiar no script; prefira checksum ou gerenciador de pacotes (ele fez Homebrew no projeto seguinte). [C]

## Termos explicados para o PM
- **Wrapper:** uma "casca" que facilita usar outra ferramenta.
- **Transcodificar:** reconverter o vídeo para outro formato (lento e perde qualidade); copiar o stream é instantâneo.
- **Binário estático:** um arquivo executável único que roda sem instalar mais nada.
- **TUI:** interface de texto no terminal, com menus.

## Ligações
- Portando 10 mil linhas de Python pra Crystal (easy-subtitle): https://akitaonrails.com/2026/03/07/portando-10-mil-linhas-de-python-pra-crystal-com-claude-easy-subtitle/
