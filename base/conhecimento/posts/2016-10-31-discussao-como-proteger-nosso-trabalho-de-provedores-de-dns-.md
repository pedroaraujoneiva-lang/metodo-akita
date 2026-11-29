# [Discussão] Como proteger nosso trabalho de provedores de DNS sofrendo ataques DDoS?

- **Fonte:** https://akitaonrails.com/2016/10/31/discussao-como-proteger-nosso-trabalho-de-provedores-de-dns-sofrendo-ataques-ddos/
- **Data:** 31/10/2016 · **Tipo:** post (experimento de infraestrutura)
- **Situação em 2026:** Datado · a preocupação (dependência de DNS de terceiros) é atemporal; a solução de forçar TTL mínimo foi superada pelo "serve-stale" (RFC 8767, 2020), que o próprio Unbound suporta, e a configuração tem erros de segurança.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Depois do ataque DDoS à Dyn (2016), o Akita montou um resolvedor DNS próprio (Unbound na AWS) para sua empresa, encaminhando ao DNS do Google e forçando cache mínimo de 2 dias, para que serviços essenciais continuem acessíveis mesmo se o DNS autoritativo deles cair; ele mesmo avisa que isso viola o protocolo e só serve para uso interno.

## Quando a LLM deve consultar este cartão
- Planejar resiliência de uma empresa a quedas de serviços externos (DNS, SaaS).
- Configurar DNS interno/resolvedor para escritório.
- Explicar ao PM o que é DNS, TTL e por que "a internet caiu" quando foi só o DNS.

## Regras práticas
1. Entenda a dependência: quando um provedor de DNS autoritativo cai, os servidores dos serviços continuam no ar; o que falha é traduzir nome em IP. [A]
2. Serviços internos com DNS em provedor diferente continuaram funcionando: diversificar provedores reduz o impacto. [A]
3. Em emergência, colocar o IP no `/etc/hosts` contorna a falha de DNS. [A]
4. Para resolvedor interno simples, use Unbound em vez de BIND (que é exagero sem servidor autoritativo). [A]
5. Libere consultas só para IPs da sua organização (whitelist); nunca deixe resolvedor recursivo aberto na internet (eles alimentam ataques de amplificação). [A]
6. Um resolvedor público **nunca** pode sobrescrever o TTL autoritativo. [A] Mesmo internamente, prefira `serve-expired: yes` (responde com dado vencido só quando a origem não responde) a `cache-min-ttl` alto, que mantém IPs errados por dias quando um serviço muda de servidor. [C]
7. Resolvedor perto geograficamente reduz latência (ele caiu de ~60 ms para <30 ms). [A]
8. Admita os limites: nem todo domínio estará em cache; é mitigação, não garantia. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Ataques como o da Dyn vão se repetir com mais frequência | IoT mal administrada, resolvedores abertos | 2016 | Sim; botnets IoT seguem ativas [C] |
| Forçar TTL mínimo de 1–2 dias teria evitado o problema | Serviços mudam de IP raramente | 2016 | Em parte; serve-stale resolve melhor sem os riscos [C] |
| Ele não é sysadmin experiente; pede revisão | Humildade declarada | 2016 | — |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Unbound | Resolvedor DNS recursivo com cache e DNSSEC | Resolvedor interno | Servidor autoritativo | Linux (`apt-get install unbound`) | Atual |
| BIND9 | DNS autoritativo e recursivo | Zonas próprias | Só cache (exagero) | Linux | Atual |
| `dig` | Consultar DNS e ver TTL | Diagnóstico | — | Linux/macOS | Atual |
| `/etc/hosts` | Fixar nome → IP | Emergência | Permanente (IPs mudam) | Linux/macOS (Windows: `C:\Windows\System32\drivers\etc\hosts`) [C] | Atual |
| Google DNS 8.8.8.8 / OpenDNS | Resolvedores públicos | Encaminhamento | — | — | Atuais (Cloudflare 1.1.1.1, Quad9 também) [C] |
| AWS EC2 t2.micro | Hospedar o resolvedor | Pequenas empresas | — | AWS | t2 é geração antiga; t4g/t3 [C] |

## Receitas e comandos
Trechos da configuração do post (Unbound):
```
cache-min-ttl: 172800      # força 2 dias (o post); prefira serve-expired [C]
cache-max-ttl: 259200
hide-identity: yes
hide-version: yes
forward-zone:
  name: "."
  forward-addr: 8.8.8.8
```
Alternativa recomendada [C]:
```
serve-expired: yes
serve-expired-ttl: 86400
access-control: <IP fixo da empresa>/32 allow
```

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar como evitar que a equipe pare quando um serviço externo cai, ele identificaria a dependência exata (aqui, DNS) e criaria uma camada local de cache, sabendo os limites. [A]
- Ele separaria o que é aceitável numa rede privada do que é proibido num serviço público (sobrescrever TTL). [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** diagnosticar a dependência real; whitelist; não abrir resolvedor.
- **Concordo em parte:** o cache longo protege no ataque, mas quebra em migrações legítimas (CDNs trocam IPs com frequência; muitos SaaS usam TTL de 60 s de propósito). [C]
- **Discordo / alternativa:** use `serve-expired` do Unbound (RFC 8767): mantém o TTL correto no dia a dia e só usa dado vencido quando o autoritativo não responde. Ganha resiliência sem servir IPs velhos. [C]

## Correções
| No original | Correto |
|---|---|
| `access-control: <seu IP público>/8 allow` | /8 libera ~16 milhões de endereços (quase um resolvedor aberto). Use /32 para um IP ou o bloco exato da empresa [C] |
| OpenDNS em 208.69.38.170 | Os resolvedores do OpenDNS são 208.67.222.222 e 208.67.220.220 [C] |
| Bloco `python:` contendo `remote-control:` | São cláusulas separadas no unbound.conf; aninhamento incorreto [C] |
| `msg-cache-slabs: 16` como "2^{número de threads}" | A recomendação é potência de 2 próxima do número de threads (ex.: 4), não 2^threads [C] |

## Termos explicados para o PM
- **DNS:** a "lista telefônica" da internet que traduz nomes (github.com) em números (IPs).
- **DNS autoritativo × recursivo:** quem é dono da resposta × quem pergunta por você e guarda em cache.
- **TTL:** por quanto tempo a resposta pode ser reaproveitada antes de perguntar de novo.
- **DDoS por amplificação:** atacante usa servidores mal configurados para multiplicar o tráfego contra a vítima.
- **Serve-stale:** usar a resposta antiga só quando a fonte está fora do ar.

## Ligações
- [Off-Topic] Comentando o Marco Civil Aprovado (redes e regulação): https://akitaonrails.com/2014/03/30/off-topic-comentando-o-marco-civil-aprovado/
