# URGENTE - Se você guarda Bitcoins em ColdCard: MOVA TUDO

- **Fonte:** https://akitaonrails.com/2026/07/31/urgente-se-voce-guarda-bitcoins-em-coldcard-mova-tudo/
- **Data:** 31/07/2026 · **Tipo:** post (análise de incidente + guia)
- **Situação em 2026:** Atual · incidente de jul/2026; as lições de engenharia (teste ponta a ponta do caminho crítico, entropia, revisão de reescritas grandes) são atemporais. Valores e versões afetadas podem ser revistos pelo fabricante.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Um `#ifndef` (que testa se a macro existe, não se vale 1) fez o firmware da ColdCard gerar sementes com um gerador previsível por mais de cinco anos (~40 a 72 bits em vez de 128+), permitindo roubo de mais de 1.000 BTC; não foi "cisne negro" nem culpa de IA, foi falta de teste ponta a ponta no caminho mais crítico do produto. Quem tem ColdCard deve criar uma semente nova e mover os fundos.

## Quando a LLM deve consultar este cartão
- Gerar chaves, tokens, senhas ou qualquer segredo aleatório em código.
- Testar o caminho crítico de um produto (o que não pode falhar).
- Revisar uma reescrita grande ou troca de biblioteca de criptografia.
- Configurar macros/flags de compilação em C/C++.
- Orientar o PM sobre autocustódia de criptomoedas.
- Responder a um incidente de segurança com comunicação honesta.

## Regras práticas
1. Todo caminho crítico precisa de teste de integração ponta a ponta que falhe se a coisa errada for chamada (ex.: "gerar carteira" realmente usa o TRNG). Revisar a função correta não basta; verifique que o binário chama essa função. [A]
2. Em C, `#ifndef X` testa se `X` está definido, não seu valor; `#define X (0)` passa. Para flags com valor, use `#if X` (e trate o caso indefinido). [A/C]
3. Reescritas gigantes (120 arquivos num commit) escondem regressões; divida e teste. [A/D]
4. Aplicar SHA-256 numa entrada previsível não cria entropia: 2^40 entradas viram 2^40 hashes enumeráveis. [A]
5. Use fontes de entropia independentes, combinadas por implementação revisada e com vetores de teste; não invente um "misturador" próprio. [A] Em aplicações comuns, use o gerador seguro do sistema/linguagem (`secrets`, `crypto.randomBytes`, `/dev/urandom`). [C]
6. "24 palavras" não garante 256 bits: o tamanho da representação não salva fonte previsível. [A]
7. Nunca digite uma semente em site, chat, extensão ou computador online, nem em "verificadores". [A]
8. Restaurar a mesma semente em outro aparelho não é migração: gere semente nova e faça transação movendo os fundos. Atualizar firmware não conserta semente antiga. [A]
9. Dados para gerar semente: 50 jogadas (≈128 bits) ou 99 (≈256 bits) de dado justo de precisão, regra escrita antes, sem rejogar; de preferência misturado a outras fontes por mecanismo auditado. [A]
10. Passphrase BIP39 cria outra carteira (sem "senha errada"); só protege se for longa, aleatória, única e guardada separada. [A]
11. Fluxo seguro: coordenador (Sparrow) monta PSBT → assinador offline mostra destino, valor e taxa → confira na tela do assinador → assina → transmite. Air gap não corrige entropia. [A]
12. Para patrimônio grande, multisig 2-de-3 com fabricantes e códigos diferentes e fontes de entropia independentes; teste restauração antes de depositar. Usabilidade também é segurança. [A]
13. Nunca compre carteira de hardware usada; compre nova do fabricante e siga a verificação de embalagem e autenticidade (lacre é tamper-evident, não tamper-proof). [A]
14. Avalie fabricantes por: modelo de ameaça publicado, origem da entropia, código livre com build reproduzível verificado por terceiros, tratamento de quem reporta falhas, o que a tela permite verificar, saída sem o fabricante (BIP39/PSBT/descriptors), cadeia de suprimentos, e se você consegue restaurar sem improviso. [A]
15. Trate bem quem reporta falhas (bounty, crédito, comunicação clara); hostilidade afasta os auditores mais capazes. [A]
16. Não culpe a ferramenta (IA) por bug humano; assuma a responsabilidade. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Foi "cisne branco", não cisne negro | Código público, risco conhecido, causa observável | 2026 | Sim |
| "IA quebrou o Bitcoin" é desculpa | O bug é básico e humano; IA no máximo acelerou a leitura | 2026 | Sim |
| Hoje não recomenda nenhuma marca de hardware wallet | Nome, secure element e anos de mercado não bastam | 2026 | Opinião dele; recomenda critérios |
| Exchange é o pior padrão para poupança da vida | Risco de contraparte | 2026 | Sim |
| Single-sig com passphrase forte é escolha compreensível | Mais fácil de operar, mas menos tolerante a falha | 2026 | Sim |
| Cultura hostil da Coinkite com pesquisadores contribuiu | Incentivos para auditar sumiram | 2026 | Opinião fundamentada; fontes concorrentes, como ele avisa |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ColdCard (Mk2/Mk3/Mk4/Mk5/Q) | Hardware wallet | — | Sementes geradas nos firmwares afetados | — | Afetada |
| Sparrow | Coordenador de carteira, PSBT, multisig | Sempre | — | Desktop | Atual |
| Bitcoin Core + Fulcrum | Nó próprio e índice Electrum | Privacidade e soberania | Achar que resolve chave fraca | Linux | Atual |
| SeedSigner, Trezor, Ledger, BitBox02, Passport, Jade | Outros assinadores | Pesquisar pelos critérios | Comprar usado | — | Atual |
| BIP32, BIP39, BIP174 (PSBT), descriptors (BIP380) | Padrões de carteira | Interoperabilidade | — | — | Atual |
| WalletScrutiny, reproducible builds | Verificação independente | Avaliar fabricante | — | Web | Atual |
| Tails | Sistema efêmero offline | Verificar semente real | — | — | Atual |

## Receitas e comandos
```c
/* Errado: passa mesmo com o RNG desligado */
#define MICROPY_HW_ENABLE_RNG (0)
#ifndef MICROPY_HW_ENABLE_RNG
#error "get a HW TRNG plz"
#endif
/* Certo (complemento): testar o valor */
#if !defined(MICROPY_HW_ENABLE_RNG) || !MICROPY_HW_ENABLE_RNG
#error "TRNG de hardware obrigatório"
#endif
```
- Migração (ordem dele): inventário → tratar semente como comprometida → escolher arquitetura nova (fora da ColdCard) → entropia nova → backup → testar restauração → conferir endereço na tela → valor pequeno → mover o resto → manter backup antigo marcado como comprometido. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir geração de token/chave/código de convite, ele usaria o gerador criptográfico padrão da linguagem e escreveria um teste que prova a fonte. [D]
- Se a equipe fizer uma reescrita grande de algo crítico, ele exigiria testes ponta a ponta do fluxo principal antes de lançar. [A/D]
- Se houver incidente, ele comunicaria claramente, assumiria a culpa e daria passos concretos aos usuários. [A]
- Se o PM perguntar onde guardar bitcoin, ele daria critérios e arquitetura proporcional ao valor, não uma marca. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a lição central de engenharia é universal: o que não é testado ponta a ponta no caminho crítico vai quebrar.
- **Concordo em parte:** "nenhuma marca" é honesto, mas para o PM leigo deixa sem ação; na prática, valores pequenos num aparelho atual comprado direto do fabricante, com restauração testada, já é muito melhor que exchange.
- **Discordo / alternativa:** nada de fundo.

## Termos explicados para o PM
- **Semente (seed) / 24 palavras:** a raiz de onde saem todas as chaves da carteira.
- **Entropia:** quantidade de imprevisibilidade; 128 bits = 2^128 possibilidades.
- **TRNG / PRNG:** gerador aleatório físico / gerador matemático que só é seguro se começar de entropia suficiente.
- **`#ifndef`:** instrução do compilador C que pergunta "este nome não existe?".
- **PSBT:** transação parcialmente assinada, que circula entre o computador e o assinador offline.
- **Multisig 2-de-3:** carteira que precisa de 2 de 3 chaves independentes para gastar.
- **Air gap:** aparelho sem conexão direta com computador ou rede.

## Ligações
- Explorando o problema escandaloso do RNG da Coinkite: https://akitaonrails.com/2026/08/01/explorando-o-problema-escandaloso-do-rng-da-coinkite/
- [Akitando] #147 - Criptografia na Prática (PRNG, entropia, Merkle, Bitcoin): https://akitaonrails.com/2023/11/10/akitando-147-criptografia-na-pratica-certificados-bittorrent-git-bitcoin/
- [Akitando] #130 - Projetos, TESTES e Estimativa: https://akitaonrails.com/2022/10/25/akitando-130-rant-projetos-testes-e-estimativa-rated-r/
