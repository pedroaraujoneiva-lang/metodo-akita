# Aguri: A Estrutura de Dados mais Legal que Você Nunca Ouviu Falar

- **Fonte:** https://akitaonrails.com/2008/02/21/aguri-a-estrutura-de-dados-mais-legal-que-voc-nunca-ouviu-falar/
- **Data:** 21/02/2008 · **Tipo:** post (tradução de artigo do blog Matasano Chargen, de Thomas Ptacek)
- **Situação em 2026:** Atemporal · busca linear/binária, árvores e radix tries são fundamentos que não mudaram; os links e o software Aguri são históricos.
- **Marcação:** [A] o texto publicado pelo Akita diz (atenção: as opiniões são do autor original, que o Akita traduziu e endossou ao publicar) · [D] deduzido · [C] complemento seu

## Em uma frase
Escolha a estrutura de dados pelo tipo de pergunta: radix tries (árvores PATRICIA) buscam por bits, em tempo proporcional ao tamanho da chave, e respondem perguntas de prefixo (roteamento IP, autocompletar) que árvores binárias e hashes respondem mal; o Aguri usa uma trie limitada + LRU para descobrir netmasks a partir do tráfego.

## Quando a LLM deve consultar este cartão
- Escolher estrutura de dados para busca: lista, array ordenado, árvore, hash, trie.
- Implementar autocompletar, busca por prefixo, roteamento por IP/CIDR, bloqueio por faixa de IP.
- Agregar dados de alto volume com memória limitada (top-N, "quem fala mais na rede").
- Explicar ao PM o que é O(n) vs O(log n).

## Regras práticas
1. Evite busca linear em coleções grandes: N itens custam até N passos. [A]
2. Busca binária em dados ordenados custa O(log n): 65 mil itens em ~16 passos; dobrar os itens acrescenta só 1 passo. [A]
3. Se os dados mudam muito, não mantenha um array ordenado (ordenar custa mais que buscar); use uma árvore balanceada. [A]
4. Use árvore (e não hash) quando precisar percorrer os itens em ordem ou buscar por faixa. [A] Hash continua melhor para busca exata simples. [C]
5. Para busca por prefixo (IP/CIDR, autocompletar, "ro*"), use trie/radix tree: o custo depende do tamanho da chave, não da quantidade de itens. [A]
6. Para resumir fluxo contínuo de dados com memória fixa, combine estrutura limitada + descarte LRU (menos usado recentemente) + agregação dos descartados no nível acima. [A técnica Aguri · D generalização]
7. Não use a implementação de radix trie do CPAN derivada do GateD ("é uma bagunça"). [A]
8. Entender tries ajuda a entender regex: uma trie é um caso especial de autômato finito determinístico (DFA). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Árvores binárias são um default melhor que hash para tabelas | Permitem navegação ordenada | Opinião do autor traduzido | Em parte: depende da necessidade; muitas linguagens usam hash por padrão e ainda funcionam bem [C] |
| Radix tries são mal documentadas | Sedgewick e Wikipedia (2008) explicam mal | 2008 | Melhorou; há boa documentação hoje [C] |
| Ciência da computação básica faz falta até a auditores (PCI) | Texto dirigido a eles | 2008 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Radix trie / PATRICIA | Busca por prefixo de bits | Roteamento, IP, autocompletar | Busca exata simples (hash basta) [C] | Qualquer | Atual |
| Aguri (Kenjiro Cho, Sony CSL) | Inferir netmasks/fontes de tráfego dominantes | Análise de tráfego de backbone | — | Unix, via pcap | Histórico |
| pcap | Captura de pacotes | Análise de rede | — | Linux/Unix/macOS | Atual (libpcap) [C] |
| Ruby (exemplo de trie do autor) | Demonstração | Estudo | Produção | Qualquer | Link histórico |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "bloquear acessos de uma faixa de IPs" ou "autocompletar nomes", ele tenderia a uma estrutura de prefixo (trie), ou à biblioteca/recurso do banco que já faz isso. [D]
- Se o PM pedir estatística de "quem mais acessa" sobre tráfego enorme, ele tenderia a estrutura de tamanho fixo com descarte LRU e agregação, não guardar tudo. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** fundamentos de complexidade e o encaixe trie ↔ prefixo.
- **Concordo em parte:** "arrays ordenados são uma porcaria": para dados que mudam pouco, array ordenado + busca binária é simples e muito rápido em cache de CPU. [C]
- **Discordo / alternativa:** na prática de 2026, para IP/CIDR use o que o banco já oferece (ex.: tipos `inet`/`cidr` do PostgreSQL com índice GiST) antes de implementar trie própria. [C]

## Correções
| No original | Correto |
|---|---|
| 10 números: "não mais do que 3 passos" (log₂10) | log₂10 ≈ 3,3; no pior caso são 4 passos |
| "procura com wildcards" = "igualdade lexicográfica" | O termo usual é busca por prefixo (correspondência de prefixo mais longo, no roteamento) [C] |

## Termos explicados para o PM
- **O(n), O(log n):** como o custo cresce com o volume. O(n) dobra quando os dados dobram; O(log n) quase não muda.
- **Trie / radix tree:** árvore em que cada passo olha um pedaço da chave (um bit, uma letra), como um índice de dicionário por letras.
- **Netmask / CIDR (/24, /16):** quantos bits iniciais de um IP identificam a rede; /24 = os três primeiros números.
- **LRU:** "menos usado recentemente"; quando falta espaço, descarta-se o que não é usado há mais tempo.
- **DFA:** máquina de estados que lê a entrada símbolo a símbolo; é a base de motores de regex.

## Ligações
- Por que Testar? (ciência da computação para programadores): https://akitaonrails.com/2007/08/25/por-que-testar/
