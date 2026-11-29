# Auto-publiquei meu próprio Livro/e-book: Competente o Suficiente

- **Fonte:** https://akitaonrails.com/2026/10/13/auto-publiquei-meu-proprio-livro-ebook-competente-o-suficiente/
- **Data:** 13/10/2026 (versão 1.0.0 em 17/10) · **Tipo:** post (bastidor técnico de projeto grande com agentes)
- **Situação em 2026:** Atual · é o exemplo mais completo do acervo de como ele organiza um projeto grande com vários agentes (inventário, contrato, verificação, rastreabilidade).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Transformar 131 posts num livro com agentes exigiu processo, não prompt: inventário lacrado por hash, estrutura como dado única fonte da verdade, capítulo piloto que vira contrato, rascunhos paralelos com registro de conflitos, marca de origem invisível por parágrafo, verificador automático tipo CI, conferência contra fontes, copidesque em três passos e leitores simulados em rodadas; "os agentes rascunham, decidir o que o texto diz continua sendo meu".

## Quando a LLM deve consultar este cartão
- Projeto grande dividido entre vários agentes (documentação, livro, migração de conteúdo, base de conhecimento como esta).
- Converter conteúdo antigo (posts, docs) em material consolidado sem perder rastreabilidade.
- Montar verificação automática e revisão de textos gerados por IA.
- Publicar documentos em vários formatos (EPUB, PDF, HTML, DOCX).

## Regras práticas
1. Faça um inventário gerado por máquina com hash (SHA-256) de cada fonte e o commit de onde foi lido; nunca edite à mão. [A]
2. Extraia cada fonte num formulário fixo (esquema YAML): tese, afirmações a conferir, o que envelhece, o que cortar; cada análise leva o hash da fonte. Toda fonte relevante tem destino ou motivo anotado de exclusão (script reprova se faltar). [A]
3. Mantenha um mapa de linhagem (qual fonte substitui qual); conte o estado mais recente e, quando ensinar, a mudança; imprimir número velho como atual é erro. [A]
4. A estrutura vive num único arquivo (fonte da verdade) que gera a configuração por script; antes de mudar estrutura, rode um script de impacto que lista tudo que depende da fonte. [A]
5. Comece com um piloto; cada dúvida resolvida vira regra escrita num contrato que todo agente lê antes (guia de voz, arquivo de continuidade com quem explica cada conceito, estrutura inteira). "É um AGENTS.md na escala de um livro." [A]
6. Rascunhe em paralelo por lotes, espere contradições, registre conflitos (ex.: dois números certos de janelas diferentes → explicite a janela) e faça passada de integração com donos de grupos que não tocam nos outros. [A]
7. Marque cada parágrafo com a origem (`<!-- src: ... -->`) e remova no build (filtro Lua do Pandoc); um comando `drift` compara hashes e aponta exatamente os parágrafos afetados quando uma fonte muda. [A]
8. Confira fatos contra oráculos (fonte original, projetos de referência, fontes primárias) com checagem adversarial; "a fonte vence o resumo, inclusive quando o resumo vem da máquina". [A]
9. Verificação automática que reprova (linter de estilo, doctor de referências/citações/proveniência, auditoria de página do PDF, verificador de gráficos, epubcheck, relatório de repetições) e testes para os próprios scripts, com teste de regressão a cada bug. [A]
10. Copidesque em 3 passos (mecânico → leitura corrida por agentes só de leitura com folha de estilo → leitura humana); "fato se confere, não se pergunta": só chega ao humano o que fonte nenhuma resolve. [A]
11. Leitores simulados (personas do público-alvo, só leitura, modelo barato) em rodadas sem ver relatórios anteriores; pare quando os problemas deixam de voltar, não pela nota (ruidosa). [A]
12. Regras editoriais que saíram disso: toda afirmação com o escopo do que foi medido; nenhum argumento que não possa perder; opinião marcada como opinião; lado contrário na forma mais forte antes de rebater; conserte o desenho em vez de pôr desculpa; história pessoal entra como evidência checável, credencial fica de fora. [A]
13. Converter post em livro: link vira citação; "hoje/ontem" vira data absoluta; números como fotografia datada; corte dumps de código; diga cada tese uma vez; explique cada termo na primeira aparição e ponha no glossário. [A]
14. Repositório público com fontes privadas: cite por apelido, mapa fora do git, hook de pré-push bloqueando nomes privados, hosts e IPs. [A]
15. Acessibilidade como contrato do build: texto alternativo e descrição para cada figura, legendas de tabela, validação automática (EPUBCheck, DAISY Ace). [A]
16. Lançamento = entrada no CHANGELOG + push de tag; CI testa, monta todos os formatos, valida e publica a release. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Os rascunhos saíram num dia; os 90% restantes foram leitura, corte e correção | primeiros 10% impressionam e dizem pouco | out/2026 | Sim |
| Modelo virou commodity; o processo em volta é o diferencial | inventário, contrato, verificador, oráculos, rastro | — | Sim |
| Livro com IA não é "escreva um livro pra mim" | precisou inventar e pilotar o processo inteiro | — | Sim |
| A conferência achou erros nos próprios posts dele | memória 96→64 GB, custo do Fable "10×" era ~2×, data do Bun | — | Fato |
| Typst resolveu PDF tipografado sem LaTeX | hifenização PT, ligaduras | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Quarto (Pandoc + Typst) | Montar livro em EPUB/PDF/HTML/DOCX | Publicação técnica | — | Fixado no repo | Atual |
| Filtros Lua do Pandoc | Remover marcas, glossário | — | — | — | Atual |
| Ruby (stdlib) + Rakefile | Scripts de verificação | — | — | — | Atual |
| matplotlib | Gráficos como código, bilíngues | Figuras | — | Python | Atual |
| epubcheck, DAISY Ace, poppler | Validação de EPUB, acessibilidade, auditoria de PDF | Todo build | — | Java/CLI | Atual |
| CSL + estilo ABNT | Citações | Bibliografia em PT | — | — | Atual |
| GitHub Actions | Release por tag | — | — | — | Atual |

## Receitas e comandos
```markdown
<!-- src: 2026/09/28/slug-do-post -->
Parágrafo derivado do post.
<!-- src: original -->
Texto novo.
<!-- src: ref:projeto/README.md -->
Fato conferido em projeto de referência.
```
`rake build` (todas as saídas) · `rake drift` (fontes que mudaram) · `rake check` · `rake fit` (ajusta capítulos com página quase vazia). [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para consolidar muita documentação com agentes, ele começaria pelo inventário com hash e pelo contrato, e faria um piloto antes de escalar. [A]
- Ao receber resumo de agente que conflita com a fonte, vale a fonte. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** é o padrão-ouro para projetos de conteúdo com vários agentes; aplica-se diretamente a bases de conhecimento como este catálogo (hash, linhagem, marcação de origem, verificação). [C aplicação]
- **Concordo em parte:** o processo completo é pesado para projetos pequenos; extraia o mínimo (inventário, contrato, marca de origem, checagem). [C]
- **Discordo / alternativa:** nada.

## Termos explicados para o PM
- **Hash (SHA-256):** "impressão digital" de um arquivo; muda se uma vírgula mudar.
- **Proveniência:** registro de onde cada trecho veio.
- **Drift:** desvio entre o derivado e a fonte depois que a fonte mudou.
- **Copidesque:** revisão de estilo e correção de texto.
- **Persona:** leitor fictício que representa um tipo de público.
- **CI:** robô que verifica cada mudança automaticamente.

## Ligações
- Livro: https://ailair.akitaonrails.com/pt-br/book/ · repositório https://github.com/akitaonrails/ai-book-2026
- Cartões 2026-10-12 (síntese), 2026-09-17 (skills), 2026-06-16 (memória).
