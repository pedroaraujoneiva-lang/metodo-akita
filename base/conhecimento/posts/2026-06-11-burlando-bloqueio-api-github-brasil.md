# Burlando o bloqueio à API do GitHub no Brasil

- **Fonte:** https://akitaonrails.com/2026/06/11/burlando-bloqueio-api-github-brasil/
- **Data:** 11/06/2026 · **Tipo:** tutorial (redes) + opinião política
- **Situação em 2026:** Datado · o bloqueio de `api.github.com` foi um evento de jun/2026 (conferir se persiste); o método de diagnóstico de rede e o padrão "fallback de proxy só onde precisa" são atemporais.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Diante de um bloqueio de rede, prove primeiro onde está o problema (site abre, API não; DNS ou rota?), tente a solução menos invasiva (DNS alternativo) e, se não resolver, use um proxy SOCKS só para as ferramentas afetadas, sem rotear o sistema inteiro nem fixar IPs.

## Quando a LLM deve consultar este cartão
- Uma ferramenta que depende de API externa começa a dar timeout.
- Diagnosticar se o problema é DNS, rota ou o serviço.
- Adicionar fallback de proxy a uma CLI/integração própria.

## Regras práticas
1. Diagnostique antes de mudar: `curl -4 -I --connect-timeout 8 --max-time 12` no site e na API; `getent ahostsv4` para ver o IP resolvido; `dig @9.9.9.9 +short` para comparar com outro DNS; `curl --resolve host:443:IP` para testar o IP direto. [A]
2. Se outro DNS dá o mesmo IP e o IP direto também falha, o bloqueio é de rota, não de DNS; trocar DNS não resolve. [A]
3. Não fixe IP de serviço grande em `/etc/hosts`/Pi-hole: IPs e rotas mudam e você esquece a gambiarra. Só como curativo temporário, documentado. [A]
4. Prefira a solução mínima: um wrapper que sobe um proxy SOCKS local e executa só o comando desejado; não mexa no sistema inteiro. [A]
5. Use `socks5h://` (com h) para que o DNS seja resolvido do outro lado do proxy. [A]
6. Alternativas mais previsíveis que Tor: VPN (com split tunneling), Tailscale com exit node no exterior, túnel SSH SOCKS para uma VPS (`ssh -N -D 127.0.0.1:9050 usuario@vps`), proxy corporativo. [A]
7. Em ferramentas próprias que dependem de API estrangeira, implemente fallback de proxy em ordem: variável específica da ferramenta → `HTTPS_PROXY`/`ALL_PROXY` SOCKS → SOCKS local em 127.0.0.1:9050 → conexão direta. [A]
8. Mude uma coisa de cada vez: prove que o direto falha, prove que o desvio funciona, só então automatize. [A]
9. Se afetado, documente com saídas de comando e reclame ao provedor com dados. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Bloqueio sigiloso de infraestrutura é "censura operacional" e, na leitura dele, ilegal | Sem transparência nem lista auditável; dano colateral | jun/2026 | Opinião política do autor |
| Todo dev brasileiro deveria ter fallback para APIs estrangeiras | Internet brasileira imprevisível | jun/2026 | Recomendação prudente |
| Bypass é curativo; não normalize | — | — | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| curl, dig, getent, ss | Diagnóstico | Sempre | — | Linux/macOS | Atual |
| Quad9 (9.9.9.9) | DNS alternativo | Bloqueio por DNS | Bloqueio por rota | — | Atual |
| Tor (SOCKS 9050) | Desvio de rota | Uso leve (`gh`) | Uso pesado/serviços que bloqueiam Tor | Linux | Atual |
| GitHub CLI (`gh`) | Afetado | — | — | — | Atual |
| nmcli / NetworkManager | Configurar DNS | — | — | Linux | Atual |
| ghpending | CLI dele, ganhou fallback | — | — | — | Atual |

## Receitas e comandos
- Wrapper `github-proxy`: se nada escuta em 127.0.0.1:9050, sobe `tor --SocksPort 127.0.0.1:9050 --DataDirectory $XDG_RUNTIME_DIR/...`, espera "Bootstrapped 100%" (até 60 s), exporta `HTTPS_PROXY/HTTP_PROXY/ALL_PROXY=socks5h://127.0.0.1:9050` e faz `exec "$@"`. Alias: `alias gh='$HOME/.local/bin/github-proxy gh'`. Teste: `gh api rate_limit --jq .resources.core.limit` → 5000. [A]
- DNS no NetworkManager: `nmcli con mod "CONEXÃO" ipv4.ignore-auto-dns yes ipv4.dns "9.9.9.9 149.112.112.112"` e reconectar. [A]

## Como o Akita decidiria (heurísticas)
- Se uma integração parar com timeout, ele diagnosticaria camada por camada antes de mexer em qualquer configuração. [A]
- Se precisar contornar, ele limitaria o desvio às ferramentas afetadas. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** método de diagnóstico, `socks5h`, solução mínima, fallback em ferramentas.
- **Concordo em parte:** Tor para tráfego autenticado com token expõe o uso a nós de saída desconhecidos (o TLS protege o conteúdo, mas a política da empresa pode proibir); uma VPS própria ou VPN corporativa é mais adequada em ambiente de trabalho. [C]
- **Discordo / alternativa:** a LLM deve tratar a parte política como opinião do autor e verificar se o bloqueio ainda existe antes de recomendar contornos. [C]

## Termos explicados para o PM
- **DNS:** a "lista telefônica" que transforma nomes (api.github.com) em endereços IP.
- **Bloqueio de rota:** o endereço é conhecido, mas o caminho até ele foi cortado.
- **Proxy SOCKS:** intermediário que leva sua conexão por outro caminho.
- **Tor:** rede que encaminha conexões por vários servidores voluntários.
- **Fallback:** plano B automático quando o caminho normal falha.

## Ligações
- Omarchy no Thinkpad (Tailscale): https://akitaonrails.com/2026/04/18/omarchy-no-thinkpad-t14-gen-6/
- Brincando de TUI (ghpending e outras ferramentas): https://akitaonrails.com/2026/06/08/brincando-tui-llms-ratatui-bubbletea/
