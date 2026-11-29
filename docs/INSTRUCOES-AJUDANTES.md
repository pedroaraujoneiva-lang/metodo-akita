# Instruções para os ajudantes: transformar o acervo do Akita em conhecimento para LLMs

## Objetivo

Estamos montando uma fonte canônica para que qualquer LLM programe e pense como Fabio Akita (blog AkitaOnRails, canal Akitando). O usuário é o gerente de produto (PM): decide bem, mas ainda não é desenvolvedor. A LLM que vai ler seus arquivos será o programador dele. **Contexto e direcionamento são o que importa:** cada cartão precisa deixar a LLM capaz de tomar decisões técnicas no estilo do Akita, com fonte, sabendo quando a ideia ainda vale em 2026 e quando não vale.

Leia primeiro, como modelo de qualidade e formato:
- `/home/claude/catalogo/llm/METODO-AKITA.md` (o protocolo que a LLM segue)
- `/home/claude/catalogo/llm/conhecimento/akitando-080.md` (um cartão completo de exemplo)

## Sua tarefa

Você recebe um lote em JSON (`/home/claude/catalogo/lotes/<lote>.json`). Cada item tem: `n`, `data`, `titulo`, `url`, `situacao` (classificação automática, pode estar errada), `tags`, `palavras`, `arquivo` (o markdown do post no disco, com front matter e texto completo).

Para **cada** post do lote, em ordem:

1. Leia o arquivo inteiro (`arquivo`). Não use a internet: tudo está no disco.
2. Decida a profundidade:
   - **Cartão completo:** o post ensina algo técnico, um método, uma opinião fundamentada, um tutorial, uma análise, um benchmark, ou é transcrição do Akitando.
   - **Cartão curto:** post pequeno (notícia, aviso, link comentado, recado) que ainda tem alguma ideia útil.
   - **Sem cartão:** puro aviso de evento, inscrição, palestrante, agradecimento. Só uma linha no arquivo do tema.
3. Escreva o cartão **logo depois de ler o post** (não acumule), em
   `/home/claude/catalogo/llm/conhecimento/posts/<data>-<slug>.md` (corte o slug em 60 caracteres).
4. No fim do lote, escreva o arquivo do tema (ver abaixo) e responda com o relatório final.

## Modelo do cartão completo

```markdown
# <Título do post>

- **Fonte:** <url>
- **Data:** <DD/MM/AAAA> · **Tipo:** <post | transcrição Akitando #N | tutorial | benchmark | ensaio | entrevista>
- **Situação em 2026:** <Atual | Atemporal | Datado | Superado | Obsoleto | Histórico | Pessoal> · <motivo em 1 frase, decidido por você depois de ler>
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
<a tese ou o ensinamento central do post>

## Quando a LLM deve consultar este cartão
- <tipos de tarefa ou pergunta do PM em que isto importa; seja concreto: "escolher banco de dados para app pequeno", "configurar deploy de Rails", "decidir se usa microserviços">

## Regras práticas
<numeradas; cada regra = situação + o que fazer + por quê + marcação + (se houver) condição em que NÃO vale>
1. <Quando ..., faça ... porque ... [A]>

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|

## Receitas e comandos
<passos ou código que ele mostra, curtos e fiéis; marque versões e o que pode ter mudado. Omita a seção se não houver>

## Como o Akita decidiria (heurísticas)
- Se o PM pedir <X>, ele tenderia a <Y>, porque <Z>. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** ...
- **Concordo em parte:** ... (por quê; o que mudou)
- **Discordo / alternativa:** ... (alternativa, ganhos e perdas)

## Correções
| No original | Correto |
|---|---|
<erros factuais, números trocados, digitação que muda sentido; omita se não houver>

## Termos explicados para o PM
- **<termo>:** <explicação simples, com analogia se ajudar>

## Ligações
- <outros posts do acervo que conversam com este, por título e url, se você souber com segurança>
```

## Modelo do cartão curto

```markdown
# <Título>
- **Fonte:** <url> · **Data:** <DD/MM/AAAA> · **Situação em 2026:** <...> · <motivo>
- **O que é:** <1 a 2 frases>
- **Ideia útil para a LLM:** <regra ou heurística, com marcação [A]/[D]>, ou "nenhuma além do registro histórico"
```

## Arquivo do tema (um por lote)

`/home/claude/catalogo/llm/conhecimento/temas/<lote>.md`, com:

1. **Mapa do tema:** os subtemas cobertos e quais posts tratam de cada um.
2. **Princípios recorrentes:** o que o Akita repete em vários posts, com links dos cartões.
3. **Heurísticas de decisão:** "Se o PM pedir X → o Akita tende a Y (fontes)". Esta é a seção mais importante: seja generoso e concreto.
4. **Tecnologias:** o que ele recomenda, o que evita, com datas (opiniões mudam).
5. **Evolução das opiniões:** onde ele mudou de ideia ao longo dos anos (com datas e fontes).
6. **Contradições e tensões:** onde posts discordam entre si.
7. **O que está datado:** ideias que não valem mais em 2026 e o substituto.
8. **Índice:** cada post do lote em 1 linha (data, título, url, profundidade do cartão, situação).

## Regras de qualidade (obrigatórias)

- **Fidelidade:** [A] só para o que está no texto. Não invente opiniões do Akita. Na dúvida, marque [D].
- **Paráfrase:** escreva com suas palavras. Citação literal só quando a frase exata importa, e curta (até 15 palavras).
- **Português do Brasil**, frases curtas, termos técnicos explicados.
- **Situação:** reavalie depois de ler. A classificação automática erra (ex.: o Akitando #81 foi marcado "Pessoal" por ter tag de games, mas é aula de computação, "Atemporal").
- **2026:** hoje é novembro de 2026. Ao julgar se algo envelheceu, use seu conhecimento até junho de 2026 e o que os posts mais recentes do próprio acervo dizem; se não tiver certeza, diga que precisa conferir.
- **Não** altere arquivos fora de `llm/conhecimento/posts/` e `llm/conhecimento/temas/`. Não use a internet. Não faça commits nem pushes.
- Trabalhe post a post, gravando cada cartão assim que terminar o post, para não perder trabalho.

## Relatório final (sua resposta)

Responda em até 300 palavras:
- quantos cartões completos, curtos e posts sem cartão;
- as 5 heurísticas mais importantes do lote;
- os posts cuja situação deve mudar no catálogo: `n`, título, situação antiga → nova, motivo;
- qualquer problema (arquivo ilegível, post truncado).
