# Off Topic: Somos Matematicamente Ignorantes

- **Fonte:** https://akitaonrails.com/2008/03/01/off-topic-somos-matematicamente-ignorantes/
- **Data:** 01/03/2008 · **Tipo:** ensaio + tradução (artigo "Coincidences: Remarkable or Random?", de Bruce Martin, Skeptical Inquirer, 1998)
- **Situação em 2026:** Atemporal · probabilidade, paradoxo do aniversário e viés de confirmação não mudam; o tema ganhou peso com métricas, testes A/B e IA.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Nossa intuição sobre probabilidade é ruim: coincidências são muito mais comuns do que parecem, padrões sempre aparecem em dados aleatórios, e só vale como conclusão o que foi especificado antes de olhar os dados.

## Quando a LLM deve consultar este cartão
- O PM tira conclusão de um número isolado ("as vendas subiram depois da mudança, então funcionou").
- Planejar um teste A/B, uma métrica de produto ou uma análise de dados.
- Escolher tamanho de hash, ID aleatório ou token (risco de colisão).
- O PM pede "qual a chance de o projeto dar certo?" e espera um percentual.

## Regras práticas
1. Quando alguém der um percentual de chance para um projeto ("90% de dar certo"), trate como chute, não como dado; peça a base do número. [A]
2. Quando encontrar um padrão nos dados depois de olhar, use-o só como hipótese e teste com um conjunto novo de dados. Só confirma tendência o que foi definido antes da inspeção. [A, tradução que ele endossa]
3. Antes de atribuir causa e efeito, olhe também os casos negativos: mil "curados" nada dizem sem os dez mil que não melhoraram. Números fora de contexto não servem para nada. [A]
4. Quando escolher tamanho de hash ou de identificador aleatório, lembre do paradoxo do aniversário: colisões aparecem muito antes do que a intuição diz (23 pessoas já dão 50% de chance de aniversário repetido). Isso é a base do "birthday attack". [A conceito · D regra]
5. Prefira a explicação mais simples (navalha de Occam) antes de supor algo extraordinário, inclusive ao depurar. [A base · D aplicação]
6. Desconfie da própria memória seletiva: lembramos dos acertos e esquecemos os erros. Registre previsões e resultados por escrito. [A diagnóstico · D solução]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Muitos programadores ignoraram estatística da faculdade | Resultado prático: ataques de colisão (birthday attack) | 2008 | Sim |
| Previsões percentuais de projeto são chute | Número arbitrário sem relação com os eventos | 2008 | Sim |
| Precisamos ser "inquisidores céticos" o tempo todo | Alguém sempre tenta nos enganar e nós nos enganamos | 2008 | Sim, ainda mais com desinformação e IA [C] |
| Conclusão precipitada trava o progresso | Investimos em mentiras e estagnamos | 2008 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Funções de hash / autenticação | Exemplo de onde colisões importam | Sempre que identificar dados por hash | Hashes curtos (ex.: MD5, SHA-1) em segurança [C] | Qualquer | Use SHA-256 ou superior; para senhas, bcrypt/argon2 [C] |
| Planilha ou laço de programa | Calcular a probabilidade de aniversário passo a passo | Para checar intuições numéricas | — | Qualquer | Atual |

## Receitas e comandos
Probabilidade de nenhuma coincidência entre n pessoas: `X(n) = 365·364·…·(366−n) / 365^n`; chance de pelo menos uma: `P = 1 − X(n)`. Com n = 23, P ≈ 0,507; n = 41, P ≈ 0,90; n = 57, P ≈ 0,99. [A, tradução]
Em Python [C]:
```python
x = 1.0
for i in range(23):
    x *= (365 - i) / 365
print(1 - x)  # ~0.507
```

## Como o Akita decidiria (heurísticas)
- Se o PM quiser lançar uma funcionalidade porque "uma métrica subiu", ele pediria a hipótese definida antes, o grupo de controle e os casos negativos. [D]
- Se o PM pedir uma estimativa com "chance de sucesso", ele recusaria o percentual inventado e falaria de riscos concretos. [D]
- Se for gerar IDs curtos para URLs ou cupons, ele calcularia o risco de colisão em vez de confiar na intuição. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a regra "especifique antes, teste com dados novos" é exatamente o que evita p-hacking em testes A/B.
- **Concordo em parte:** "ninguém consegue prever o futuro" é verdade para eventos únicos, mas previsões probabilísticas calibradas (com histórico) têm valor; o problema é o número sem base, não toda estimativa. [C]
- **Discordo / alternativa:** nada relevante.

## Termos explicados para o PM
- **Colisão de hash:** duas entradas diferentes que geram a mesma "impressão digital"; como dois clientes com o mesmo número de pedido.
- **Paradoxo do aniversário:** em 23 pessoas, já é 50% provável que duas façam aniversário no mesmo dia.
- **Viés de confirmação:** lembrar só do que confirma o que já acreditamos.
- **Teste A/B:** mostrar duas versões a grupos diferentes e comparar o resultado.

## Ligações
- Off Topic: Inimigos da Razão (2007): https://akitaonrails.com/2007/08/23/off-topic-inimigos-da-razo/
- [Off-Topic] Matemática, Trolls, Haters e Discussões de Internet (2013): https://akitaonrails.com/2013/10/30/off-topic-matematica-trolls-haters-e-discussoes-de-internet/
