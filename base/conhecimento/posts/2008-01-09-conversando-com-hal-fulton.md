# Conversando com Hal Fulton

- **Fonte:** https://akitaonrails.com/2008/01/09/conversando-com-hal-fulton/
- **Data:** 09/01/2008 · **Tipo:** entrevista
- **Situação em 2026:** Histórico · conversa com o autor de "The Ruby Way"; desejos dele (VM usável, hash ordenado) foram atendidos no Ruby 1.9; os conselhos sobre metaprogramação e aprendizado seguem atuais.
- **Marcação:** [A] o Akita diz (ou o entrevistado, indicado) · [D] deduzido · [C] complemento seu

## Em uma frase
Hal Fulton elogia a concisão, a tipagem dinâmica e a regularidade do Ruby, pede cuidado para não ser "esperto demais" com metaprogramação e lembra que Ruby não é ferramenta para programação de sistemas, onde C ainda reina.

## Quando a LLM deve consultar este cartão
- Decidir se usa metaprogramação ou código explícito.
- Decidir se Ruby serve para um tipo de programa (web × sistemas/daemons/compiladores).
- Recomendar como aprender Ruby.

## Regras práticas
1. Não seja "esperto demais": metaprogramação existe para ser usada, mas pode ser mal usada; use quando simplifica de verdade. [A, Fulton]
2. Ruby serve bem para aplicações, ferramentas internas, processamento de texto e análise; para programação de sistemas (compiladores, servidores de baixo nível) use C ou similar. [A, Fulton] (em 2026 também Rust/Go/Zig [C])
3. Web não é toda a programação: daemons, compiladores e apps de rede pedem outras ferramentas e livros. [A, Fulton]
4. Para aprender: participe da comunidade, leia código real e, sobretudo, brinque com a linguagem. [A, Fulton]
5. Use `attr_accessor` e afins: concisão é uma das forças do Ruby. [A, Fulton]

## Decisões e opiniões
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Tipagem dinâmica tira pesos que você nem sabia que carregava [Fulton] | Variáveis sem tipo, objetos com classe | 2008 | Sim para Ruby; debate segue [C] |
| Rails não existiria sem metaprogramação [Fulton] | — | 2008 | Sim |
| Japoneses usam menos metaprogramação que americanos [arton, citado pelo Akita] | Estilos diferentes | 2008 | Observação cultural |
| "Ruby em Ruby" (Rubinius) é importante [Fulton] | Menos dependência de C | 2008 | Rubinius parou; ideia vive em partes do CRuby escritas em Ruby [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby 1.8 / YARV (1.9) | Linguagem / VM | — | — | — | Ruby 3.x [C] |
| Hash ordenado | Desejo do Fulton | — | — | — | Hashes preservam ordem de inserção desde Ruby 1.9 [C] |
| C | "Assembly universal" para sistemas | Programação de sistemas | Apps de negócio | Qualquer | Ativa |
| Livros The Ruby Way, Pickaxe | Aprender Ruby | Base | — | — | Edições novas existem (The Ruby Way 3ª ed., 2015) [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um daemon de rede de alto desempenho, Ruby não é a primeira escolha. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** parcimônia com metaprogramação; aprender usando.
- **Concordo em parte:** "não escreverei 3ª edição" — saiu em 2015 [C].
- **Discordo / alternativa:** —

## Termos explicados para o PM
- **Metaprogramação:** código que cria ou muda código em tempo de execução.
- **Daemon:** programa que roda em segundo plano no servidor.
- **Extensão em C:** parte de uma biblioteca Ruby escrita em C para ser rápida.

## Ligações
- "Conversando com David Black", "Conversando com Avi Bryant - Parte 1", "Conversando com Evan Phoenix" (mesmo lote).
