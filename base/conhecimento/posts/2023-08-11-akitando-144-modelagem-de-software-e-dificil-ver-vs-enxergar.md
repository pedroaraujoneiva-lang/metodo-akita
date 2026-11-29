# [Akitando] #144 - Modelagem de Software é Difícil? | "Ver" vs "Enxergar"

- **Fonte:** https://akitaonrails.com/2023/08/11/akitando-144-modelagem-de-software-e-dificil-ver-vs-enxergar/ · vídeo https://www.youtube.com/watch?v=SmYQcaP1Jgw
- **Data:** 11/08/2023 · **Tipo:** transcrição Akitando #144 (ensaio)
- **Situação em 2026:** Atemporal · modelagem nasce do domínio do negócio e da experiência, não de receita; vale igual com LLMs, que também precisam do contexto do negócio para modelar bem [C].
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Não existe jeito certo de modelar software: a modelagem emerge de entender as regras de negócio (o domínio) e de evoluir com o sistema; livros de DDD e padrões dão vocabulário, mas só fazem sentido com quilometragem em código real.

## Quando a LLM deve consultar este cartão
- Modelar tabelas e classes de um sistema novo (usuários, produtos, pedidos, endereços).
- O PM pedir "um e-commerce" ou "um sistema igual ao X".
- Decidir se usa DDD, microsserviços, CQRS, event sourcing, padrões de projeto.
- Encontrar ou isolar uma regra de negócio que vai mudar (ex.: percentual, política).
- Explicar ao PM por que tutoriais e cursos não equivalem a um produto real.

## Regras práticas
1. Antes de discutir padrão ou arquitetura, entenda a regra de negócio. Se a regra estiver errada, a implementação estará errada, siga o livro que seguir. [A] Pergunte ao PM como o negócio funciona de verdade antes de criar tabelas. [D]
2. Desconfie dos exemplos de escola (Animal → Cachorro). Em sistemas reais, os conceitos importantes são abstratos e maiores do que parecem. [A]
3. "Usuário" raramente é uma tabela só: identificação, autenticação (hash, salt, seed de 2FA), redefinição de senha (token de uso único, com IP para auditoria), endereços (cobrança ≠ entrega, vários endereços, presentes), pontos de fidelidade, perfis (funcionário, fornecedor, cliente). [A]
4. Em varejo, o item vendável é o SKU (modelo + versão + cor + tamanho), não o produto genérico; estoque é por SKU. [A]
5. Preço não é um campo fixo: é resultado de custo, impostos (ICMS etc.), região e estratégia. [A]
6. Considere normas do setor e leis desde o início: PCI DSS para cartão, LGPD/GDPR para dados pessoais. [A]
7. Regras de negócio que podem mudar (ex.: 10% de overbooking) não devem ficar escondidas no meio de um método; extraia para uma "política" com nome (padrão Strategy) e constante nomeada. [A]
8. Bounded context (DDD) não é sinônimo de microsserviço: dá para ter contextos num monolito com módulos e namespaces. [A]
9. Não aplique tudo de DDD em tudo; event sourcing e CQRS só onde trazem benefício, senão é overengineering. "Saber onde usar é mais importante que saber como." [A]
10. Leia livros de modelagem aos poucos e volte a eles com experiência; no primeiro ano de carreira, eles rendem pouco. [A]
11. Aprenda rodando sistemas reais de código aberto (Spree, Magento, WordPress): subir banco, NGINX, cache e segredos é igual em qualquer linguagem. [A]
12. Modelagem e arquitetura respondem às mudanças de prioridade do negócio ao longo do tempo; o software nunca está "pronto". [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Clean Code, DDD, GoF, PoEAA são inúteis no primeiro ano | Faltam problemas reais para entender os porquês | 2023 | Sim |
| Livros de modelagem dão vocabulário, não respostas | Software é abstrato, sem medidas físicas | 2023 | Sim |
| Nenhum livro ou curso ensina um produto real inteiro | Spree é ~34× o app do livro de Rails; Magento 2 tem ~2 milhões de linhas | 2023 | Sim |
| Não dá para inovar um setor aos 20 anos sem ter trabalhado nele | Sem experiência não se conhece o domínio | recorrente | Opinião forte; vale como alerta [D] |
| Programador que acha os outros "burros" entrega pouco valor | Domínio vem de marketing, finanças, vendas | 2023 | Sim |
| Comece a carreira em empresas reais, qualquer porte, por mais de 1 ano | Mentoria e domínio só se aprendem dentro | 2023 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Tokei | Contar linhas de código por linguagem | Avaliar tamanho de projeto | — | Todos (Rust) | Atual |
| Spree Commerce | E-commerce em Rails (hoje API + front Next.js) | Estudo, loja real | — | — | Atual |
| Magento 2 (Adobe Commerce) | E-commerce em PHP | Estudo de sistema grande | — | — | Atual |
| Git (`git checkout -b teste <tag>`) | Voltar a versões antigas para estudar a evolução | Estudo de código | — | Todos | Atual |
| Livros AOSA (The Architecture of Open Source Applications, The Performance of..., 500 Lines or Less) | Decisões de design contadas pelos autores | Junior a pleno | — | aosabook.org, grátis | Atual |

## Receitas e comandos
- Padrão "política" (Strategy) do livro de DDD [A]:
```java
public int makeBooking(Cargo cargo, Voyage voyage) {
  if (!overbookingPolicy.isAllowed(cargo, voyage)) return -1;
  int confirmation = orderConfirmationSequence.next();
  voyage.addCargo(cargo, confirmation);
  return confirmation;
}
class OverbookingPolicy {
  public static double OVERBOOKING = 1.1;
  public boolean isAllowed(Cargo cargo, Voyage voyage) {
    double maxBooking = voyage.capacity() * OVERBOOKING;
    return (voyage.bookedCargoSize() + cargo.size()) <= maxBooking;
  }
}
```
(No original falta um parêntese no `return`; corrigido acima. [C])

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "um e-commerce", ele perguntaria primeiro sobre SKUs, estoque, endereços, impostos, pagamento e leis, e começaria pela versão mínima. [D]
- Se o PM disser "a taxa é 10%", ele colocaria a taxa numa política/constante nomeada, porque vai mudar. [A]
- Se o PM sugerir microsserviços para separar módulos, ele lembraria que módulos num monolito resolvem o mesmo problema de fronteira. [A]
- Se o PM pedir "igual ao Mercado Livre", ele explicaria a diferença de escala (anos, milhões de linhas) e cortaria escopo. [A/D]
- Se faltar conhecimento do domínio, ele mandaria conversar com quem opera o negócio (vendas, financeiro). [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** domínio antes de padrão; extrair políticas; bounded context ≠ microsserviço; leitura gradual dos clássicos.
- **Concordo em parte:** "livros inúteis no primeiro ano". Para o PM e a LLM, o vocabulário de DDD (domínio, contexto, política) já ajuda a conversar; o que não se deve é aplicar tudo ao pé da letra.
- **Discordo / alternativa:** em 2026 é possível explorar um código grande (Magento, Spree) com ajuda de LLM em poucas horas; isso acelera o "ver" mas não substitui viver o negócio. O ponto central do Akita continua.

## Correções
| No original | Correto |
|---|---|
| "Domain Driven Development" (Eric Evans) | Domain-Driven Design |
| Padrão "chain-of-command" | Chain of Responsibility |
| ERP da SAP "tem meia década de idade" | cerca de meio século (SAP R/1 é de 1973) |
| Totus | TOTVS (criou a linguagem AdvPL) |
| Capela Sistina com o Juízo Final pintada de 1508 a 1512 | O teto (com a Criação de Adão) é de 1508-1512; o Juízo Final foi pintado depois, 1536-1541 |
| Michelangelo estudou escultura "sob a tutelagem de Lorenzo de' Medici" | Estudou no jardim de esculturas dos Medici, com o escultor Bertoldo di Giovanni, sob patrocínio de Lorenzo |
| "Responsability" (CQRS) | Responsibility |

## Termos explicados para o PM
- **Modelagem:** representar o negócio em tabelas e classes.
- **Domínio / regra de negócio:** como a empresa realmente funciona (impostos, estoque, entregas).
- **SKU:** código de cada variação vendável (modelo + cor + tamanho).
- **DDD (Domain-Driven Design):** abordagem que organiza o software em torno do domínio do negócio.
- **Bounded context:** fronteira dentro da qual um termo tem um único significado (ex.: "produto" na fábrica ≠ "produto" na loja).
- **Strategy / política:** separar uma regra variável num objeto próprio, fácil de achar e trocar.
- **Overengineering:** construir mais complexidade do que o problema pede.

## Ligações
- [Akitando] #120 - Discutindo Gestão (o código é a especificação): https://akitaonrails.com/2022/06/13/akitando-120-discutindo-gestao/
- [Akitando] #131 - Sua Segurança é uma DROGA (hash, salt, TOTP no cadastro): https://akitaonrails.com/2022/11/08/akitando-131-sua-seguranca-e-uma-droga-gerenciadores-de-senhas-2fa-encriptacao/
