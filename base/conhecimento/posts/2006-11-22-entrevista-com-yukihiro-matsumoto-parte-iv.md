# Entrevista com Yukihiro Matsumoto: parte IV (Como ser um programador melhor)

- **Fonte:** https://akitaonrails.com/2006/11/22/entrevista-com-yukihiro-matsumoto-parte-iv/ (tradução de Artima, 2003)
- **Data:** 22/11/2006 · **Tipo:** entrevista (tradução)
- **Situação em 2026:** Atemporal · conselhos de carreira e de design (ler código, aprender paradigmas, fundamentos, interface primeiro) não envelheceram.
- **Marcação:** [A] texto traduzido (falas do Matz) · [D] deduzido · [C] complemento seu

## Em uma frase
Fique melhor lendo código dos outros, aprendendo linguagens de paradigmas diferentes, estudando fundamentos em vez de ferramentas, automatizando para ser "preguiçoso" e cuidando primeiro da interface (para pessoas e para máquinas).

## Quando a LLM deve consultar este cartão
- Desenhar uma API, um protocolo entre sistemas ou uma tela: começar pela interface.
- Planejar estudo do PM ou de um júnior.
- Decidir entre consertar o interior de um sistema ou mudar sua interface.

## Regras práticas
1. Defina a interface (tela, API, formato de dados) antes do interior; interior ruim se conserta, interface ruim mata o produto. [A]
2. Para entender um algoritmo rápido, leia e execute código real com debugger, além do livro. [A]
3. Automatize tarefas repetitivas: trabalhe duro para trabalhar menos. [A]
4. Invista em fundamentos (matemática, algoritmos, como pessoas pensam); ferramentas mudam rápido. [A]
5. Aprenda linguagens de outros paradigmas (funcional, lógico como Prolog) para ganhar outras formas de pensar. [A]

## Decisões e opiniões (do Matz)
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Ler código é melhor que só escrever | Código mostra como o autor pensou | 2003 | Sim |
| Interface é tudo para o usuário | Ninguém usa sistema com interface ruim | 2003 | Sim |
| Não foque em ferramentas | Ferramentas mudam, fundamentos não | 2003 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Prolog | Aprender programação lógica (regras) | Estudo de paradigma | Produto comum [C] | Qualquer | Nicho |
| Debugger | Ver algoritmo executando | Aprender e depurar | — | Qualquer | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir uma integração entre sistemas, defina primeiro o contrato (formato, campos, erros) e só depois implemente. [D]
- Se uma tarefa manual se repete, proponha automatizar. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** tudo. Com LLMs gerando código, ler e revisar código virou habilidade ainda mais central.
- **Concordo em parte:** —
- **Discordo / alternativa:** —

## Termos explicados para o PM
- **Interface:** a "superfície" de um sistema: tela para pessoas, API ou protocolo para máquinas.
- **Paradigma:** estilo de programar (orientado a objetos, funcional, lógico).

## Ligações
- Partes I a III; Akitando #29 "O que eu devo estudar?" (mesmo lote).
