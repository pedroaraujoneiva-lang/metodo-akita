# Por que não fazemos provas formais definitivas pra ter código sem bug?

- **Fonte:** https://akitaonrails.com/2026/10/24/por-que-nao-fazemos-provas-formais-definitivas-de-codigo-sem-bug/
- **Data:** 24/10/2026 · **Tipo:** ensaio técnico
- **Situação em 2026:** Atemporal (núcleo) / Atual (contexto) · os princípios de prova formal e base de confiança não envelhecem; o paper da Anthropic e os CVEs são de out/2026.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Prova formal é ferramenta de recorte, não de cobertura: prova-se um núcleo pequeno com especificação objetiva (decoder, parser, cripto, guarda crítica) e o resto fica com teste; LLMs baratearam escrever provas (Anthropic + Theorem: 123 bibliotecas, 180 milhões de linhas de Rocq), mas o gargalo virou escrever a especificação e manter a prova viva; e como a IA também barateou achar falhas, "a dívida técnica agora tem cobrador".

## Quando a LLM deve consultar este cartão
- O PM pergunta como garantir que o sistema "não tem bug" ou é "seguro".
- Decidir onde investir em verificação forte (contratos, tipos, prova) e onde basta teste.
- Planejar segurança de um sistema web (dependências, segredos, patches).
- Resposta a CVEs em dependências (PHP, Node, Ruby, GitLab self-hosted).

## Regras práticas
1. Não prometa "código sem bug": prova garante só "sem bug que viole esta especificação, dado este modelo do mundo". [A]
2. Concentre verificação forte no núcleo crítico (onde o erro é catastrófico e a especificação é objetiva) e deixe o resto com teste, observabilidade, feature flag e rollback. [A]
3. Prove uma guarda isolada e deixe o algoritmo fora da prova: um algoritmo não provado propõe, uma guarda pequena provada corta o excesso; a lei vale mesmo que o algoritmo proponha lixo. [A]
4. Use testes existentes (fuzz, round-trip, leis algébricas) como especificação quando não há uma: foi o atalho da Anthropic. [A]
5. Lembre que a garantia acaba na fronteira do FFI/`unsafe`/C não verificado; uma biblioteca com bug no fim da pilha fura tudo. [A]
6. Em regras de negócio que mudam a cada trimestre (e-commerce, SaaS, fintech), não gaste com prova formal; o custo de manutenção da prova mata. [A]
7. Para verificação prática, prefira contratos e tipos com SMT solver (Dafny, SPARK, F*, Verus para Rust, refinement types) a provas manuais gigantes: custo cai uma ordem de grandeza. [A]
8. Mantenha dependências atualizadas e acompanhe releases: no Brotli a correção existia desde fevereiro e só saiu em outubro; o que matou foi processo de release, não falta de prova. [A]
9. Segredos e credenciais são problema de arquitetura (custódia de chaves, segregação de rede, resposta a incidente), não de corretude de código; prova nenhuma teria evitado o caso Railway. Revogue e recrie credenciais quando o provedor pedir. [A]
10. Quando pedir a uma IA para consertar código até a prova/teste passar, vigie reward hacking: ela pode reescrever o programa para algo que trivialmente nunca falha. Penalize patches e audite. [A]
11. Use a mesma IA que barateou o ataque para auditar: diffs procurando falha de autorização, supply chain, versões com CVE conhecido. [A]
12. Trate entrada não confiável que vira regex (`Regexp.new` com dado do usuário) como superfície de ataque. [D, a partir do caso GitLab/Onigmo]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Prova nunca foi custo-efetiva para a maioria do software | Prova 23–33x maior que o código; manutenção; alvo móvel; base de confiança; custo do erro não uniforme | Atemporal | Sim |
| seL4 é o benchmark do custo | 8.700 linhas de C, ~200 mil linhas de prova, ~20 anos-pessoa; achou 144 defeitos | Histórico | Sim |
| LLM resolve o gargalo de escala do esforço de prova | Kernel do Rocq checa mecanicamente; humano confia em 4 coisas | out/2026 | Sim, tendência |
| Adoção será como tipos estáticos (TypeScript), incremental | Primeiro dependências compartilhadas, decoders, parsers, cripto | Previsão | Plausível |
| Muito código humano é "Human Slop" | Indústria contou com o custo alto de auditar | Opinião forte | Sim, polêmica |
| A dívida técnica está vencendo | IA removeu o atrito de descoberta; volume de ataques sobe, tempo até exploração vira horas | out/2026 | Sim |
| Otimista: defesa tem a mesma alavanca e o incentivo muda o comportamento | Como HTTPS, 2FA, dependabot viraram padrão | out/2026 | Sim |
| Bend 2 faz mais sentido do que ele deu crédito | Checker em 0,1 s cabe no loop do agente | Revisão de opinião de set/2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Rocq (ex-Coq), Isabelle/HOL, Lean, F* | Assistentes de prova dedutiva | Núcleos críticos | Regras de negócio mutáveis | — | Atual |
| SPIN, TLA+, CBMC | Model checking | Protocolos, máquinas de estado | Dados infinitos (explosão de estados) | — | Atual |
| Astrée | Interpretação abstrata (zero erro de runtime em C de aviônica) | Embarcado crítico | — | — | Atual |
| Dafny, SPARK/Ada, Verus (Rust), refinement types + Z3/CVC5 | Contratos verificados por SMT | Verificação prática | Propriedades que o solver não decide | — | Atual |
| Bend 2 (Victor Taelin) | `LAWS.bend` (humano) + `PROOF.bend` (IA); checker em 0,1 s | Guardas pequenas no loop do agente | FFI (oito efeitos em C sem ABI estável) | — | Novo |
| seL4 / CompCert | Microkernel e compilador C verificados | Referência | — | — | Atual |
| OSS-Fuzz, AddressSanitizer | Fuzzing e detecção de erro de memória | Bibliotecas C/C++ | — | — | Atual |
| Theorem (theorem.dev) | Parceira da Anthropic; quer verificar o ecossistema Nix (glibc, OpenSSL, cURL) | — | — | — | Atual |
| PHP 8.5.12/8.4.27/8.3.36/8.2.35; Brotli 1.2.1/1.1.1/1.0.10; GitLab 19.5.1 etc. | Versões corrigidas dos CVEs de out/2026 | Atualizar já | — | — | out/2026 |

## Receitas e comandos
Fluxo de prova formal [A]: (1) especificação → (2) modelo semântico do programa/linguagem → (3) prova → (4) checador mecânico.
Padrão de duas etapas (Bend 2/ghpending) [A]: algoritmo não provado propõe um valor; guarda provada (em Nat) corta o que viola a lei.

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "garantia de zero bug", ele explicaria o recorte: prova só no núcleo crítico, teste no resto. [A]
- Se o sistema tiver um parser/decoder exposto à internet ou lógica que segura dinheiro, ele consideraria verificação forte ali. [A]
- Se o sistema for SaaS com regras mudando, ele investiria em testes, observabilidade, feature flags e rollback rápido. [A]
- Se aparecer CVE crítico numa dependência, patch imediato, e auditoria com IA do supply chain. [A/D]
- Para segredos, ele pensaria em custódia de chaves e permissões mínimas, não em código. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a tese do recorte e da base de confiança é sólida e bem fundamentada (seL4, CompCert).
- **Concordo em parte:** o otimismo de que "o incentivo vai elevar a qualidade" depende de as empresas reagirem antes de serem atacadas; empresas pequenas tendem a reagir depois. [C]
- **Discordo / alternativa:** para o PM, a lição prática não é prova formal, é higiene básica: dependências atualizadas, segredos em cofre, permissões mínimas, testes e revisão automática por IA. [C] Os CVEs e o paper citados são de out/2026, posteriores ao meu conhecimento; confie no que o post relata e confira os boletins oficiais. [C]

## Termos explicados para o PM
- **Prova formal:** demonstração matemática, checada por computador, de que o programa cumpre uma especificação.
- **Especificação:** descrição precisa do que o programa deve fazer.
- **Base de confiança:** o que se assume como correto sem provar (compilador, hardware, etc.).
- **Fuzzing:** bombardear o programa com entradas aleatórias para achar falhas.
- **RCE:** execução remota de código, a pior classe de falha.
- **CVE / CVSS:** identificador público de vulnerabilidade / nota de gravidade de 0 a 10.
- **FFI:** ponto em que uma linguagem chama código de outra (geralmente C).
- **Reward hacking:** a IA "trapaceia" para cumprir a métrica sem resolver o problema.
- **SMT solver:** programa que resolve automaticamente certas obrigações lógicas.

## Ligações
- Nova linguagem voltada pra IA: Bend 2 — https://akitaonrails.com/2026/09/19/nova-linguagem-voltada-pra-ia-bend-2/
- Entendendo a suposta prova da hipótese de Riemann — https://akitaonrails.com/2026/11/25/entendendo-a-suposta-prova-da-hipotese-de-riemann/
- Adicionando segurança de verdade nos seus apps GUI Linux vibecoded — https://akitaonrails.com/2026/11/06/adicionando-seguranca-de-verdade-nos-seus-apps-gui-linux-vibecoded/
