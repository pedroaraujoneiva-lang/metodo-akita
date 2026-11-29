# Como o Bitcoin Força Consenso entre os Generais Bizantinos?

- **Fonte:** https://akitaonrails.com/2017/11/01/como-o-bitcoin-forca-consenso-entre-os-generais-bizantinos/
- **Data:** 01/11/2017 · **Tipo:** post (explicação técnica)
- **Situação em 2026:** Atemporal (fundamentos) · com erro na conclusão · a explicação de cadeia de hashes e Proof of Work segue correta; os números de hardware/hashrate são de 2017; e a afirmação final de que o ajuste de dificuldade impede um atacante com mais de 50% do poder de hash está errada.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Blockchain é uma lista ligada de blocos em que cada bloco guarda o hash do anterior (estrutura de primeiro ano de faculdade); o consenso entre desconhecidos vem do Proof of Work: achar um "nonce" que gere hash com N zeros é caro, verificar é barato, e quem quiser reescrever a história precisa refazer esse trabalho.

## Quando a LLM deve consultar este cartão
- O PM pergunta o que é blockchain ou se "precisa de blockchain" num projeto.
- Explicar hash, Proof of Work, mineração, confirmações.
- Avaliar segurança de redes de consenso.
- Escolher banco de dados (blockchain não é banco eficiente).

## Regras práticas
1. Leia a fonte primária antes de ter opinião: o paper de Satoshi é curto (~30 min para um programador mediano). [A]
2. Entenda pelo modelo mental simples: lista ligada + árvore de Merkle + hash SHA-256. [A]
3. Blockchain é um banco distribuído cru: ineficiente e com consulta praticamente só por identificador. Não use como banco de dados de aplicação. [A] Só considere blockchain quando o requisito é registro compartilhado entre partes que não confiam entre si e sem dono central. [C]
4. Proof of Work explora a assimetria: encontrar o nonce custa muito (0,19 s para 4 zeros no exemplo; muito mais na rede real); verificar custa microssegundos. [A]
5. Espere confirmações antes de considerar uma transação definitiva (convenção de 6 blocos ≈ 1 hora). [A]
6. Atacar exige superar o poder de hash da rede: em 2017, ~1 milhão de máquinas, ~US$ 1,5 bilhão mais energia. [A] O que protege é o custo e o incentivo econômico, não o ajuste de dificuldade (ver Correções). [C]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Programadores têm preconceito contra cripto sem ler o paper | Paper é curto e simples | 2017 | Opinião; leitura do paper continua recomendável |
| Blockchain é "praticamente impossível" de quebrar | Custo do hash power | 2017 | Para o Bitcoin, ataque é caríssimo; moedas menores sofreram ataques de 51% (ex.: Ethereum Classic, 2019/2020) [C] |
| É um banco distribuído inferior a Redis/Cassandra em eficiência | Consulta pobre | 2017 | Sim |
| O básico cabe em ~20 linhas de Ruby | Exemplo de Gerald Bauer | 2017 | Sim (didático) |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| SHA-256 (`Digest::SHA256`) | Hash criptográfico | Integridade, assinaturas | Senhas (use bcrypt/argon2) [C] | Ruby/qualquer | Atual |
| Merkle tree | Resumir muitas transações num hash | Verificação eficiente | — | — | Atual |
| Proof of Work | Consenso sem permissão | Bitcoin | Sistemas com participantes conhecidos (use BFT/Raft) [C] | — | Atual no Bitcoin; Ethereum migrou para Proof of Stake em 2022 [C] |
| Antminer S9 | ASIC de mineração (14 TH/s, US$ 1.500) | — | — | — | Obsoleto [C] |
| awesome-blockchains (Gerald Bauer) | Exemplos didáticos | Estudo | — | Ruby | Repositório de referência |

## Receitas e comandos
```ruby
def compute_hash_with_proof_of_work(difficulty = "00")
  nonce = 0
  loop do
    hash = Digest::SHA256.hexdigest(nonce.to_s + "123")
    return [nonce, hash] if hash.start_with?(difficulty)
    nonce += 1
  end
end
```

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "blockchain é seguro?", ele explicaria a assimetria custo de achar × custo de verificar e o custo de superar o hash da rede. [A]
- Se o PM quiser "guardar dados num blockchain", ele lembraria que é um banco ineficiente com consulta pobre. [A] [D: para dados da aplicação, PostgreSQL resolve]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** explicação didática de hash, PoW e confirmações; ler o paper.
- **Concordo em parte:** "impossível de quebrar": para o Bitcoin o custo é proibitivo, mas não é impossível em teoria; e redes pequenas já foram atacadas. [C]
- **Discordo / alternativa:** para a maioria dos projetos que pedem "blockchain" (rastreabilidade, auditoria), um banco relacional com log imutável e assinaturas resolve com custo muito menor. [C]

## Correções
| No original | Correto |
|---|---|
| Tolerância a falhas bizantinas "resolvida" por Liskov e Castro (1999) | O problema dos Generais Bizantinos é de Lamport, Shostak e Pease (1982); o PBFT de Castro e Liskov (1999) resolve para participantes conhecidos; o Bitcoin usa outra solução (consenso de Nakamoto, probabilístico) [C] |
| Dificuldade ajustada "para que o nó mais rápido leve ~10 min" | É recalculada a cada 2016 blocos (~2 semanas) para que a **rede inteira** produza um bloco a cada ~10 min em média [C] |
| Ao somar hash power, "a dificuldade se ajusta" e o atacante não quebra | Errado: o ajuste vale para todos e é lento; quem tem mais de 50% do hash produz a cadeia mais longa e pode reverter blocos recentes (gasto duplo). A defesa real é o custo econômico [C] |
| Bloco com "ponteiros anterior/próximo" | Cada bloco referencia só o anterior (pelo hash) [C] |

## Termos explicados para o PM
- **Hash:** "impressão digital" de um dado; qualquer mudança gera outro valor.
- **Nonce:** número que o minerador vai testando até o hash ficar como a regra exige.
- **Proof of Work:** prova de que alguém gastou muito processamento.
- **Confirmações:** quantos blocos foram empilhados depois do seu; mais blocos, mais difícil desfazer.
- **Ataque de 51%:** quem controla a maioria do poder de processamento pode reescrever o passado recente.

## Ligações
- Akitando #67 - Entendendo Conceitos Básicos de CRIPTOGRAFIA (Parte 1): https://akitaonrails.com/2019/11/21/akitando-67-entendendo-conceitos-basicos-de-criptografia-parte-1-2/
- Akitando #68 - Criptografia (Parte 2): https://akitaonrails.com/2019/11/26/akitando-68-entendendo-conceitos-basicos-de-criptografia-parte-2-2/
- Aguri (estruturas de dados): https://akitaonrails.com/2008/02/21/aguri-a-estrutura-de-dados-mais-legal-que-voc-nunca-ouviu-falar/
