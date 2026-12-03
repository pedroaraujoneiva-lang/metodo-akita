# Passagem para a sessão da Galáxia de Estudos (dados v2026-11)

Cole este documento na sessão que tem o código do painel. Esta entrega traz só **dados e texto**; o código não foi tocado.

## Escopo desta versão

A Galáxia mostra duas coisas:

1. **A parte de estudo:** grade de 8 semestres, núcleo BASE e aulas/leituras do acervo do Fabio Akita ligadas a cada disciplina.
2. **Uma página "Como instruir uma LLM"** (rota sugerida `/metodo`), que apresenta o método de trabalho.

**Fora do escopo:** a base técnica para LLMs (cartões de conhecimento, regras, `INDICE.md`). Ela **não** entra na Galáxia. Por isso os JSONs não apontam para cartões, só para os links públicos dos posts.

## Arquivos (pasta `galaxia/`)

| Arquivo | O que é |
|---|---|
| `grade-referencia.json` | Grade de referência: 8 semestres, 44 disciplinas, núcleo BASE de 11. |
| `akita-por-disciplina.json` | Posts e vídeos do Akita ligados a cada disciplina. |
| `posts-sem-disciplina.json` | Trilhas extras: conteúdo didático que não coube em nenhuma disciplina. |
| `como-instruir-uma-llm.md` | Texto da página do método (Markdown, ~97 linhas). |

## Formatos

**grade-referencia.json**

```json
{"versao":"2026-11",
 "nucleo_base":[{"id","nome","area","presenca_10_univ","descricao_curta"}],
 "semestres":[{"numero":1,"disciplinas":[
   {"id","nome","area","base":true,"presenca_10_univ":3,"pre_requisitos":["id"]}]}]}
```

- `id` em kebab-case, único. As disciplinas do BASE aparecem em `nucleo_base` **e** no seu semestre (`base: true`).
- `presenca_10_univ`: em quantas das 10 universidades analisadas a disciplina é obrigatória (`null` nas optativas).
- `pre_requisitos` são ids; serve para desenhar órbitas, trilhas ou setas.

**akita-por-disciplina.json**: objeto `{ "<disciplina_id>": [ item, ... ] }`.

```json
{"n":569,"titulo":"...","url":"https://akitaonrails.com/...","data":"2020-06-04",
 "situacao":"Atemporal","tipo":"aula|leitura|referencia","por_que":"1 frase",
 "aviso":"(só se não for Atual/Atemporal)","aula_pronta_url":"(só no n=569)"}
```

- Cada lista vem **ordenada da melhor porta de entrada para a mais avançada**. Mantenha a ordem.
- `tipo`: `aula` = transcrição do Akitando didática; `leitura` = post técnico; `referencia` = entrevista, lista de livros, benchmark.
- `aviso` aparece em Datado, Superado, Obsoleto, Histórico e Pessoal: mostre junto do item.
- Um post pode estar em até 3 disciplinas.
- `calculo-i` tem lista vazia (o acervo não cobre cálculo). Mostre "sem aulas do Akita ainda", sem esconder o planeta.

**posts-sem-disciplina.json**: objeto `{ "<assunto>": [ item, ... ] }` com o mesmo formato de item, sem ordem didática (Atemporal, Atual, Datado, por data). Cada assunto pode virar uma trilha extra.

## Dados em números

44 disciplinas; 268 posts distintos ligados (382 ligações); 82 posts em trilhas extras; 43 das 44 disciplinas têm ao menos um post. As listas mais curtas são Álgebra Linear e Métodos Numéricos (1 item), Lógica e Mobile (2) e Sistemas Digitais (3).

## Como sugerimos exibir

- **Galáxia:** cada semestre é um anel; cada disciplina, um planeta. O **BASE** fica no **núcleo central**, com as 11 disciplinas de `nucleo_base`.
- **Aula pronta:** o Akitando #80 é a primeira aula de "Introdução à Computação" (núcleo BASE). Use `aula_pronta_url` para abrir a aula completa: https://claude.ai/artifact/RtrptvcKCJ4jMVNftc415J
- **Planeta:** mostre um **contador** de aulas do Akita (itens com `tipo: "aula"`), ao lado do total de itens.
- **Estrelas/luas:** os itens de cada disciplina, na ordem do arquivo.
- **Filtro por situação**, com estas cores:

| Situação | Cor |
|---|---|
| Atual | verde |
| Atemporal | azul |
| Datado | amarelo |
| Superado | laranja |
| Obsoleto | vermelho |
| Histórico | roxo |
| Pessoal | cinza |

  Padrão sugerido: Atual e Atemporal ligados; os demais desligados até o usuário ativar. Não dependa só da cor (use também rótulo de texto).
- **Ao clicar num item:** abrir o `url` do post (link externo, em nova aba), mostrando `por_que` e `aviso`.
- **Trilhas extras:** uma seção "Trilhas extras" lista os assuntos de `posts-sem-disciplina.json`.
- **Página do método:** renderize `como-instruir-uma-llm.md` como rota própria (ou seção) do site. O texto traz crédito e licença; mantenha-os.

## Regras do projeto

1. **Não juntar (merge) PR sem o usuário dizer "pode juntar".** Abrir o PR e esperar.
2. **Nenhum dado da empresa do usuário** no código, nos dados, nos textos, nos commits ou nos PRs.
3. **Conferir os links** (todos os `url` e o `aula_pronta_url`) antes de publicar; links quebrados vão para o relatório, não ficam escondidos.
4. **Crédito:** conteúdo do Akita é de Fabio Akita (CC BY-NC-SA 4.0). Mostre o crédito no site e linke sempre a fonte original; sem uso comercial.
5. **Sem informação pessoal** do usuário nos arquivos nem na interface.
6. **A base técnica de LLMs fica fora do site.** Não copie cartões nem regras para a Galáxia.

## Pontos de atenção

- **A página do método reflete a versão 6** do Método Akita (dez/2026: 836 posts, 750 cartões, 17 temas; contraponto sempre completo, cartão exato, skill com a base completa e testes de regressão). Se o método mudar de novo, atualize `como-instruir-uma-llm.md`.
- A ligação entre disciplinas e posts foi feita por curadoria a partir de título, tags, área e resumo, não pela leitura integral de cada post. Se alguma ligação parecer fraca, é ajuste de dados, não de código.
- Os dados refletem o catálogo de 2026-11. Se a situação de algum post mudar, os JSONs precisam ser regenerados.
