# [Off-Topic] Uma Nova Era para a Microsoft

- **Fonte:** https://akitaonrails.com/2016/03/31/off-topic-uma-nova-era-para-a-microsoft/
- **Data:** 31/03/2016 · **Tipo:** ensaio (história + análise do anúncio do "Bash on Windows" e do Xamarin gratuito)
- **Situação em 2026:** Histórico · acertou a direção (Windows + Linux viraria opção de dev), mas a primeira versão (WSL1) era limitada; a realização veio com WSL2 (2019-2020). A previsão sobre Xamarin não se sustentou (substituído por .NET MAUI).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Com o subsistema Linux no Windows 10 e o Xamarin gratuito, a Microsoft (era Nadella) voltava a ser relevante para desenvolvedores não-.NET; o Windows poderia virar o melhor custo-benefício: ferramentas Linux + Office/Adobe/jogos na mesma máquina.

## Quando a LLM deve consultar este cartão
- Explicar por que linguagens como Ruby, Python e PHP funcionam mal no Windows "puro".
- Decidir se o PM pode usar Windows para desenvolvimento web.
- Contexto histórico de plataformas (Java/.NET, Web 2.0, mobile, cloud).

## Regras práticas
1. Ruby, Python, PHP foram feitos para Unix/Linux; no Windows nativo "nunca funcionaram 100%". Rode-os num Linux de verdade (VM, ou a camada Linux do Windows). [A]
2. Entenda a diferença: Cygwin recompila programas para um semi-Linux; Wine traduz Windows→Linux; o subsistema Linux do Windows traduz chamadas Linux→Windows e roda o mesmo binário do Ubuntu. [A]
3. Ferramentas novas de infraestrutura e dados (Cassandra, Hadoop, Spark, Elasticsearch, Go, Rust, Elixir) são feitas por quem usa Linux/Mac; espere atrito se usar no Windows nativo. [A]
4. Ambiente gráfico de desenvolvimento web é o navegador; não é preciso desktop Linux para desenvolver web. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Windows 10 com Bash pode virar a melhor escolha custo-benefício | Linux + Office + Adobe + jogos + hardware bom (Surface, Razer) | 2016 | Sim após WSL2; em 2016 foi otimista (ver post seguinte) |
| Apple parou após a morte de Jobs | Só iterações desde 2011-2012 | 2016 | Datado: Apple Silicon (2020) mudou o quadro [C] |
| Android KitKat (2013) igualou o iOS | — | 2016 | Histórico |
| Estamos na era dos serviços e do big data | Assinaturas, dados | 2016 | Sim; agora era da IA [C] |
| Saída de Ballmer e entrada de Nadella foram o divisor | Fim da cultura "só pode haver um" | 2016 | Sim, consenso [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Bash on Windows / WSL | Linux dentro do Windows | Dev web em Windows | Produção | Windows 10+ | WSL2 é o padrão para dev no Windows [C] |
| RubyInstaller | Ruby nativo no Windows | — | Projetos Rails sérios (A) | Windows | Ainda existe; WSL preferido [C] |
| Cygwin | Ambiente semi-POSIX | — | — | Windows | Nicho |
| Xamarin | Apps iOS/Android em C# | 2016 | — | Win/Mac | Suporte encerrado em 2024, sucedido por .NET MAUI [C] |
| SQL Server no Linux | Banco MS em Linux | Shops Microsoft | — | Linux | Atual |
| AWS EC2 | Clusters baratos sob demanda | — | — | Nuvem | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM usa Windows e quer Ruby/Python, ele indicaria rodar Linux por baixo, nunca o port nativo. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a análise de que linguagens Unix sofrem no Windows nativo e que a camada Linux mudaria o jogo.
- **Concordo em parte:** "2016 é o ano do Linux no desktop": o WSL1 tinha falhas graves (o próprio Akita mostra 12 dias depois); a promessa só se cumpriu com WSL2.

## Termos explicados para o PM
- **WSL (Windows Subsystem for Linux):** recurso do Windows para rodar Linux sem dual boot.
- **Syscall (chamada de sistema):** pedido que um programa faz ao sistema operacional (abrir arquivo, usar rede).

## Ligações
- O Ano do Linux no Desktop, pela Microsoft?? · https://akitaonrails.com/2016/04/12/o-ano-do-linux-no-desktop-pela-microsoft/
- [Akitando] #60 - Entendendo WSL 2 · https://akitaonrails.com/2019/09/04/akitando-60-entendendo-wsl-2-e-uma-curta-historia-sobre-windows-nt/
