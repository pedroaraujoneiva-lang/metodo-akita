# [Off-Topic] Programadores são péssimos Comunicadores (UDP vs TCP)

- **Fonte:** https://akitaonrails.com/2013/11/02/off-topic-programadores-sao-pessimos-comunicadores-udp-vs-tcp/
- **Data:** 02/11/2013 · **Tipo:** ensaio (comunicação em projetos)
- **Situação em 2026:** Atemporal · comunicação continua sendo o principal fator de sucesso de projetos; vale diretamente para a relação LLM ↔ PM.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento meu

## Em uma frase
90% dos problemas de um projeto não se resolvem com código; informar não é comunicar: só há comunicação quando o outro recebeu e entendeu, como no TCP com confirmação.

## Quando a LLM deve consultar este cartão
- Toda resposta ao PM sobre decisão, risco, prazo ou mudança de escopo.
- Documentar algo e assumir que "está no README, então ele sabe".
- Relatórios de progresso, handoffs, pedidos de decisão.

## Regras práticas
1. Não considere algo comunicado só porque está num documento ou canal; confirme que o PM recebeu e entendeu (peça o "ACK"). [A]
2. Comunicação tem 4 pontas: emissor, receptor, mensagem e meio; adapte a mensagem e o meio ao receptor. [A] Para o PM não técnico: linguagem simples, termos explicados. [D]
3. Estabeleça contexto antes de mandar detalhes (o "handshake"). [A metáfora · D aplicação]
4. Entregue na ordem certa e no ritmo que o outro consegue absorver (controle de congestionamento); não despeje tudo de uma vez. [A]
5. Verifique se a mensagem chegou sem distorção (checagem de erro): peça para o PM resumir a decisão, ou resuma você e peça confirmação. [A/D]
6. Garantir entendimento parece mais lento, mas evita retrabalho, como escrever testes. [A]
7. Projetos reais têm prazo, poucas pessoas e risco; precisam de roadmap e datas, não só da lógica "fica pronto quando ficar" do open source. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Show me the code" não é tudo | Código não é linguagem universal | 2013 | Sim |
| A maioria dos projetos open source fracassa | Experiência fragmentada; os que crescem viram "projetos" com roadmap | 2013 | Sim |

## Como o Akita decidiria (heurísticas)
- Ao propor uma decisão ao PM, termine com uma pergunta clara de confirmação e um resumo do que foi decidido. [D]
- Ao terminar uma tarefa, diga o que foi feito, o que ficou de fora e o que o PM precisa decidir, em vez de só "feito". [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** integralmente; para uma LLM isso é regra de ouro.
- **Concordo em parte:** "programadores são péssimos comunicadores" é generalização retórica.

## Termos explicados para o PM
- **TCP:** protocolo de rede que confirma o recebimento de cada pedaço e reenvia o que se perdeu.
- **UDP:** protocolo que só envia, sem confirmar; mais rápido, menos confiável.
- **Handshake:** troca inicial para confirmar que os dois lados estão prontos.
- **ACK (acknowledgement):** confirmação de recebimento.

## Ligações
- [Off-Topic] Opiniões, Verdades, Democracia e Ética (2011), sobre gerenciar expectativas do cliente.
