# Tradução: Scrum Flácido

- **Fonte:** https://akitaonrails.com/2009/02/03/tradu-o-scrum-fl-cido/
- **Data:** 03/02/2009 · **Tipo:** tradução (Martin Fowler) + longas observações do Akita
- **Situação em 2026:** Atemporal · "processo de gestão sem práticas técnicas leva a código bagunçado" continua o diagnóstico mais comum em times ágeis.
- **Marcação:** [A] o Akita diz ou endossa ao traduzir · [D] deduzido · [C] complemento seu

## Em uma frase
Scrum sem práticas técnicas (testes, refatoração, integração contínua, simplicidade) vira "Scrum flácido": o processo anda, mas o código apodrece e o time desacelera.

## Quando a LLM deve consultar este cartão
- Montar o fluxo de trabalho de um projeto (com ou sem Scrum).
- Decidir se escreve testes, quando refatorar, quando reescrever.
- O PM quer "só planejamento ágil", sem investir em qualidade de código.
- Definir o que é "pronto" para uma história.

## Regras práticas
1. Adotar um processo de gestão ágil exige adotar práticas técnicas junto; as do XP são um bom ponto de partida. [A]
2. Faça a coisa mais simples que funciona (YAGNI); não adicione funcionalidade antes da hora. [A]
3. Diante de incerteza, faça um "spike": pare, entenda o problema, estude alternativas. [A]
4. Refatorar (melhorar sem mudar comportamento) é diferente de reescrever; não reescreva só porque "novo é melhor". [A]
5. Sem testes não há refatoração segura; escreva testes antes ou junto. [A]
6. Todo bug encontrado vira um teste que impede a regressão. [A]
7. Escreva histórias ("como X, quero Y por causa de Z"), não tarefas ("fazer X"); assim fica claro o critério de aceitação e o "pronto". [A]
8. Propriedade coletiva: todos se sentem responsáveis por todo o código. [A]
9. Integre com frequência (commits pequenos, rodando a suíte de testes); não guarde uma semana de código só na sua máquina. [A]
10. Repositório é obrigatório e "santuário": nada de editar direto no servidor de produção; nada entra no repositório com problema deliberado. [A]
11. Não otimize sem medir; 100× mais rápido num trecho que pesa 0,5% do total é perda de tempo. [A]
12. Desconfie de geradores automáticos de código que produzem código difícil de manter. [A]
13. Na contratação, proatividade, autodidatismo e comunicação valem mais que a suposta competência técnica. [A]
14. Se o time não é maduro para se autogerir, a liderança tem obrigação de puxar as práticas técnicas. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| A parte de gestão é adotada fácil; a técnica, não | Decisão vem de cima e gerentes não são técnicos | 2009 | Sim |
| O "cowboy" de ontem pode virar bom programador | Basta querer | 2009 | Sim |
| Ele mesmo já fez muito projeto que virou legado rápido | Autocrítica | 2009 | — |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Scrum | Gestão ágil | Com práticas técnicas | Sozinho | — | Atual |
| XP (TDD, refatoração, CI, propriedade coletiva, spikes) | Práticas técnicas | Sempre | — | — | Atual |
| Geradores automáticos de código | Gerar código | Com cuidado | Quando o código gerado é difícil de manter | — | Hoje inclui LLMs: mesmo alerta [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser "andar mais rápido pulando testes", ele diria que isso é Scrum flácido e que o ganho vira dívida. [A/D]
- Se a LLM escrever código sem teste para um bug corrigido, ele exigiria o teste de regressão. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** praticamente tudo; integração contínua e testes automatizados viraram padrão de mercado.
- **Complemento:** o alerta sobre geradores de código se aplica diretamente a LLMs: código gerado sem teste e sem revisão é dívida instantânea. [C]

## Termos explicados para o PM
- **Qualidade interna:** quão fácil é mexer no código (o usuário não vê, mas sente na velocidade de entrega).
- **Spike:** investigação curta para tirar uma dúvida técnica antes de decidir.
- **Integração contínua:** juntar o código de todos várias vezes ao dia, rodando os testes automaticamente.
- **Teste de regressão:** teste que garante que um bug corrigido não volta.

## Ligações
- Tradução: Dívida Técnica — https://akitaonrails.com/2008/12/18/tradu-o-d-vida-t-cnica/
- [Off-Topic] As 5 disfunções de equipes em código — https://akitaonrails.com/2009/05/31/off-topic-as-5-disfun--es-de-equipes-em-c-digo/
