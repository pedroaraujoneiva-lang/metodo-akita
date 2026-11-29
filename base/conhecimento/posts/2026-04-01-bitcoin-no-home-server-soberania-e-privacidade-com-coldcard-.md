# Bitcoin no Home Server: Soberania e Privacidade com Coldcard, Sparrow e Fulcrum

- **Fonte:** https://akitaonrails.com/2026/04/01/bitcoin-no-home-server-soberania-e-privacidade-com-coldcard-sparrow-e-fulcrum/
- **Data:** 01/04/2026 · **Tipo:** tutorial (infra self-hosted + segurança)
- **Situação em 2026:** Atual · arquitetura e princípios de segurança valem; versões (Bitcoin Core 28, Fulcrum 2.1) e tamanho da blockchain mudam.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Separe papéis: a chave privada fica num dispositivo offline (Coldcard), o desktop só observa e monta transações (Sparrow, watch-only), e o servidor de casa valida e indexa (bitcoind + Fulcrum), para não depender de exchange nem vazar dados para servidores públicos.

## Quando a LLM deve consultar este cartão
- Guardar segredos/chaves com separação de papéis (o padrão vale além de Bitcoin).
- Subir serviço stateful (banco, índice, node) em Docker com cuidado de desligamento, permissões e montagem.
- Princípios de hardening de um serviço caseiro.

## Regras práticas
1. Separe quem guarda a chave (offline), quem coordena (desktop sem chave) e quem fornece infraestrutura (servidor). Cada peça faz uma coisa. [A]
2. Nunca compre hardware wallet de segunda mão; só do fabricante ou revendedor autorizado, conferindo lacre e firmware. [A]
3. Celular velho como signer offline (AirGap Vault) serve para estudo ou orçamento baixo, não para patrimônio relevante. [A]
4. Carteira desktop apontando para servidor público vaza endereços, saldo e histórico; use seu próprio servidor Electrum (Fulcrum) sobre seu próprio full node. [A]
5. Serviço stateful precisa de parada graciosa (`stop_grace_period: 5m`), volume explícito e UID/GID alinhados ao dono real do storage. [A]
6. Não publique portas que não precisam ser públicas (RPC só na rede interna do Compose); plaintext só na LAN, TLS fora dela. [A]
7. Autentique por arquivo de cookie montado em leitura em vez de senha fixa espalhada em compose, logs e healthcheck. [A]
8. Verifique de verdade que o storage montou antes do Docker subir; YAML bonito não prova nada. [A]
9. Dados grandes e reconstruíveis (índice do Fulcrum) em subvolume separado, fora dos snapshots automáticos. [A]
10. Disco: abaixo de 1 TB nem comece; 2 TB confortável (blockchain ~726 GB em mar/2026, mais índices). [A]
11. Hardening sem teatro: rede mínima, segredo mínimo, privilégio mínimo, desligamento limpo, storage verificado, documentação. [A]
12. Carteira quente (Lightning, cartão cripto) é "carteira de bolso": saldo pequeno, nunca cofre. [A]
13. Não use alavancagem; preço de curto prazo não muda a infraestrutura. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Segurança de verdade raramente vem do caminho fácil | Conveniência concentra risco | — | Sim |
| Infra sensível deve ser "chata" e previsível | Menos esperteza no YAML | — | Sim |
| Exchange é risco de custódia | Casos como Bybit 2025 | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Coldcard | Assinar offline (microSD/PSBT) | Patrimônio relevante | Comprada usada | Dispositivo | Atual |
| Sparrow Wallet | Carteira desktop watch-only | Coordenar transações | — | Linux, macOS, Windows | Atual |
| bitcoind (Bitcoin Core 28) | Full node | Validar sem confiar em terceiros | Disco < 1 TB | Docker | Versão muda |
| Fulcrum | Servidor Electrum privado | Com full node | — | Docker | Atual |
| AirGap Vault | Celular velho como signer | Estudo/orçamento | Patrimônio grande | Android/iOS | Atual |
| Phoenix, Breez, ZEUS | Lightning no celular | Gasto diário | Guardar muito | Celular | Atual |
| RedotPay, Bitrefill | Gastar cripto | Viagem, gift cards | Como cofre | — | Atual |

## Receitas e comandos
- `bitcoin.conf`: `server=1 txindex=1 prune=0 rpcbind=0.0.0.0 rpcallowip=172.0.0.0/8 rpcthreads=16 rpcworkqueue=512 dbcache=1024 maxmempool=512`. [A]
- Fulcrum: `db_mem=8192`, `bitcoind_clients=8`, `peering=false`; portas 50001 (LAN) e 50002 (TLS). [A]
- Compose: healthcheck `bitcoin-cli ping`; Fulcrum `depends_on: condition: service_healthy`, datadir do node montado `:ro` para ler o `.cookie`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM precisar guardar um segredo crítico (chave de assinatura, certificado), ele separaria o lugar que guarda do lugar que usa. [D]
- Se o PM pedir para expor um serviço, ele perguntaria quais portas realmente precisam sair da rede interna. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** separação de papéis e hardening básico.
- **Concordo em parte:** custo de operação (1–2 TB, manutenção) só compensa para quem tem volume ou exigência de privacidade alta. [C]
- **Discordo / alternativa:** para a maioria dos projetos de software comuns, nada disso é necessário; o princípio útil é o de segredos e serviços stateful. [C]

## Termos explicados para o PM
- **Cold storage / airgap:** guardar a chave num aparelho que nunca toca a internet.
- **PSBT:** transação "pela metade", montada num lugar e assinada em outro.
- **Watch-only:** carteira que vê o saldo mas não consegue gastar.
- **Full node:** computador que confere sozinho todas as regras do Bitcoin.
- **Stateful:** serviço que guarda dados importantes e não pode ser derrubado de qualquer jeito.

## Ligações
- Migrando meu Home Server com Claude Code: https://akitaonrails.com/2026/03/31/migrando-meu-home-server-com-claude-code/
