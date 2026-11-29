# Ex Manga Downloadr, um exercício com Elixir

- **Fonte:** https://akitaonrails.com/2015/11/18/ex-manga-downloadr-um-exercicio-com-elixir/ (código: github.com/akitaonrails/ex_manga_downloadr)
- **Data:** 18/11/2015 · **Tipo:** tutorial (projeto de aprendizado)
- **Situação em 2026:** Atual · o raciocínio (pipeline de transformações, pattern matching, tarefas concorrentes com limite, testes com stub de I/O) segue válido em Elixir; detalhes envelheceram (HTTPotion → Req/Finch, `String.rjust` → `String.pad_leading`, `Task.async_stream` com `max_concurrency` resolve o "chunking" manual).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Reescrever um projeto pequeno e conhecido (um baixador de mangás) é a melhor forma de aprender uma linguagem nova; em Elixir isso vira um pipeline `url |> capítulos |> páginas |> imagens |> downloads |> PDFs`, com concorrência por processos leves que precisa de limite para não estourar timeouts.

## Quando a LLM deve consultar este cartão
- **Aprender/avaliar uma linguagem nova** com um projeto prático.
- Escrever scraper ou downloader concorrente.
- Testar código que depende de rede e disco.

## Regras práticas
1. Para aprender uma linguagem, reimplemente um projeto pequeno que você já conhece. [A]
2. Pense o programa como cadeia de transformações dos dados de entrada até o resultado; comece numa função grande, depois extraia funções pequenas e encadeie. [A]
3. Scraper é ótimo candidato a TDD: um teste por etapa (índice, capítulo, página). [A]
4. Não dispare centenas de requisições simultâneas a um site externo: limite a concorrência (lotes de ~80) e defina timeout. [A] (em Elixir atual, `Task.async_stream(max_concurrency: n)` [C])
5. Trate falhas de rede com retry; supervisão sem retry ainda derruba o fluxo. [A, como dúvida aberta · C solução]
6. Nomeie arquivos com números preenchidos com zeros à esquerda para que a ordenação alfabética seja a correta. [A]
7. Testes que chamam o site real servem como alarme de mudança de layout; para I/O interno, use stubs (Mock), sabendo que isso acopla o teste à implementação. [A]
8. Sem estado global, funções pequenas facilitam refatorar e testar. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Elixir parece "um Ruby melhorado" | Dinamismo + sintaxe familiar | 2015 | Opinião; paradigma é bem diferente |
| Refatorar e TDD são mais suaves sem estado global | Funções isoladas | 2015 | Sim |
| O pipe `|>` deixa o fluxo legível | Elimina aninhamento | 2015 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Elixir (Task, Enum, OptionParser, ExUnit) | Linguagem/bibliotecas | Concorrência e CLI | — | Linux/macOS | Ativo |
| HTTPotion | Cliente HTTP | — | Hoje | — | Obsoleto; use Req/Finch [C] |
| Floki | Parse de HTML com seletores CSS | Scraping | — | — | Ativo [C] |
| Mock | Stub em testes | I/O | Abuso (acopla) | — | Hoje Mox é preferido [C] |
| Porcelain + ImageMagick (mogrify, convert) | Chamar programas externos | Redimensionar e gerar PDF | — | Linux/macOS | ImageMagick ativo; `System.cmd` basta [C] |
| Typhoeus (versão Ruby) | HTTP paralelo | — | — | — | Ativo |

## Receitas e comandos
```elixir
pages =
  chapters
  |> Task.async_stream(&ChapterPage.pages/1, max_concurrency: 80, timeout: 30_000)  # [C]
  |> Enum.flat_map(fn {:ok, {:ok, list}} -> list end)
```

## Como o Akita decidiria (heurísticas)
- PM quer avaliar linguagem X: protótipo de um utilitário real e pequeno antes de decidir. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** método de aprendizado; pipeline; limite de concorrência.
- **Concordo em parte:** raspar sites tem questões legais e de termos de uso; o próprio autor deixa a discussão de lado. [A/C]
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| "scrapper" | scraper [C] |
| "Workflow.compile_pdfs(Workflow.optimize_images(directory))" como equivalente do pipeline inteiro | equivalente simplificado; o completo aninha todas as etapas [C] |

## Termos explicados para o PM
- **Scraper:** programa que lê páginas web e extrai dados delas.
- **Processo (Erlang/Elixir):** tarefa levíssima da VM, não um processo do sistema operacional.
- **Stub/mock:** substituto falso de uma parte do sistema usado em testes.

## Ligações
- "[Small Bites] Downloader para MangaReader" (2014), "Ex Manga Downloadr - Parte 3", "Flertando com Crystal", "[Manga-Downloadr] Portando de Crystal para Ruby" (mesmo lote).
