# [Akitando] #121 - Introdução a Redes: Como Dados viram Ondas? | Parte 1

- **Fonte:** https://akitaonrails.com/2022/07/01/akitando-121-entendendo-transferencia-de-sinais-digitais-introducao-a-redes-parte-1/
- **Data:** 01/07/2022 · **Tipo:** transcrição Akitando #121
- **Situação em 2026:** Atemporal · física de sinais, multiplexação e comutação de pacotes não mudaram; só os números de mercado (Wi-Fi, 5G, planos) envelheceram.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
A internet escala porque trocou circuitos exclusivos (telefone, modem discado) por pacotes pequenos compartilhados no mesmo meio; para raciocinar sobre rede é preciso saber converter bits em bytes e ter ordem de grandeza das velocidades.

## Quando a LLM deve consultar este cartão
- Estimar tempo de upload/download, backup em nuvem ou migração de dados ("quanto tempo leva para subir 2 TB para o S3?").
- Explicar ao PM a diferença entre megabit e megabyte num plano de internet ou num requisito de banda.
- Decidir se a rede (cabo, Wi-Fi, 4G/5G) é gargalo de um sistema.
- Escolher cabo ou equipamento de rede para escritório ou casa.
- Explicar por que a internet funciona com pacotes e o que é stateless.

## Regras práticas
1. Quando ler velocidade de rede, lembre que está em **bits** por segundo; divida por 8 para ter bytes por segundo. 300 Mbps ≈ 37 MB/s. [A]
2. Antes de prometer prazo de transferência grande (backup, migração), faça a conta: tamanho em bytes ÷ (velocidade ÷ 8), e some folga, porque a velocidade real oscila. Ex.: 15 TB a 150 Mbps de upload ≈ 9 a 10 dias. [A]
3. Upload doméstico costuma ser bem menor que download; se o sistema depende de enviar dados (backup, câmeras, vídeo), dimensione pelo upload. [A observação · D regra]
4. Para streaming de vídeo comum, poucos megabits bastam (acima de ~3 Mbps). Não superdimensione a banda do usuário final. [A]
5. Em rede local, 1 Gbps já sobra para a maioria; na dúvida compre cabo Cat 6. Cat 5e serve para gigabit; Cat 7/8 quase ninguém precisa. [A]
6. Velocidades sem fio anunciadas são de pico, em condição ideal; espere bem menos na prática e muita variação. [A]
7. Frequência mais alta = mais velocidade, menos alcance e menos penetração em paredes (Wi-Fi 5 GHz vs 2,4 GHz; 5G mmWave). Escolha 2,4 GHz para alcance e 5 GHz para velocidade perto do roteador. [A]
8. O modem/roteador do provedor é ruim em tudo que acumula (modem, roteador, Wi-Fi). Para poucos aparelhos, tanto faz; para uso pesado, deixe só o modem e use roteador próprio. [A]
9. Para aprender a programar, qualquer computador serve; quem não extrai o máximo de uma máquina fraca desperdiça uma forte. [A]
10. Ao comparar ordens de grandeza, use potências de 2 para memória e armazenamento (1 KiB = 1024 bytes). Para taxas de rede, o padrão é decimal (1 Mbps = 1.000.000 bits/s). [A potências de 2 · C correção de rede]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Comutação de pacotes é o que permite a escala da internet | Circuito trava o canal inteiro mesmo ocioso; pacotes compartilham as "faixas da rodovia" | Histórico, anos 60 até hoje | Sim |
| Megabit vs megabyte confunde quase todo mundo | Planos anunciam bits; marketing e histórico de 300 bps | 2022 | Sim |
| Usar múltiplos de 1000 é "só marketing"; o certo é sempre potência de 2 | Computação é binária | 2022 | Em parte: vale para RAM; para taxa de rede e discos o padrão oficial é decimal [C] |
| 1 Gbps em casa é sobra; a maioria não precisa de mais que 100 Mbps | O maior volume é streaming | 2022 | Sim para a média; homelab e upload de vídeo mudam a conta |
| Roteador combo do provedor é fraco | Experiência dele; desliga e usa TP-Link | 2022 | Sim, em geral |
| Não existe "computador melhor para aprender" | Ele aprendeu com 6 MHz e 1 MB | 2022 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Speedtest (Google, Ookla), Fast.com | Medir internet | Diagnóstico rápido | Fast tende a inflar um pouco [A] | Navegador | Atual |
| LibreSpeed | Speedtest open source para rede local (PC ↔ NAS) | Medir sua LAN | — | Self-hosted, qualquer | Atual |
| Fibra óptica | Transmissão por luz, alta banda e distância | Backbone, planos rápidos | — | — | Atual |
| Cabo Ethernet Cat 5e/6/7 (RJ-45) | Rede local cabeada | Cat 6 na dúvida | Cat 5 e abaixo: obsoleto | — | Atual (Cat 6/6a padrão) |
| Wi-Fi 5 / Wi-Fi 6 | Rede sem fio | Mobilidade | Transferências grandes | — | Wi-Fi 6/6E comum; Wi-Fi 7 já no mercado [C] |
| 4G LTE / 5G | Rede celular | — | — | — | 5G sub-6 GHz difundido; mmWave ainda raro [C] |
| ADSL (CAP, DMT), modem discado (PPP, SLIP) | Internet sobre linha telefônica | — | — | — | Histórico/Obsoleto |
| AWS Glacier | Backup barato de acesso raro | Backup de backup | Dados acessados com frequência | Nuvem | Atual (hoje S3 Glacier classes) [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "subir todo o acervo para a nuvem", ele faria antes a conta de dias pela banda de upload real e avisaria que pode levar semanas. [A]
- Se o PM perguntar se precisa de internet mais rápida, ele perguntaria o uso real; para streaming e navegação, 100 Mbps basta. [A]
- Se o PM perguntar qual cabo comprar, Cat 6. [A]
- Se o PM quiser desempenho de rede em casa ou escritório, ele separaria modem e roteador, e usaria cabo nos pontos que transferem muito. [A/D]
- Antes de falar de Docker ou arquitetura web, ele explicaria os fundamentos de rede. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** bits vs bytes, cálculo de prazo, pacotes vs circuitos, frequência vs alcance. Base sólida e útil.
- **Concordo em parte:** "potência de 2 sempre". Para memória, sim; mas operadoras, discos e o SI usam base 10, e a IEC criou KiB/MiB para o binário. Ao calcular prazo de rede, use 1 Mbps = 10^6 bits/s; o erro de 2,4% a 10% raramente muda a decisão.
- **Concordo em parte:** os números de mercado envelheceram: fibra de 1 Gbps já é comum no Brasil em 2026 e Wi-Fi 7 existe. A lógica não muda.

## Correções
| No original | Correto |
|---|---|
| Canal de download do ADSL ia até "1.5 kilohertz" | 1,5 megahertz (ele mesmo disse MHz antes) |
| 2G com pico de "64 kilobytes por segundo" | Na ordem de dezenas de kilobits por segundo (GPRS/EDGE ~ 40 a 200 kbps) [C] |
| Múltiplos de 1000 são "só marketing" | Taxas de rede e capacidade de discos são decimais por norma (SI); binário usa KiB/MiB [C] |
| TV aberta em HD trafega na faixa de 5 GHz | TV digital aberta usa UHF (centenas de MHz) [C] |
| PDP-11 com ~15 MHz e ~2 KB de RAM | Os números estão subestimados para RAM (PDP-11 endereçava 64 KB, depois até MBs); precisa conferir [C] |
| Demo da Ajato "lá por 1993" | Ajato é do fim dos anos 90; data provavelmente trocada, precisa conferir [C] |

## Termos explicados para o PM
- **Bit / byte:** bit é um 0 ou 1; byte são 8 bits. Velocidade de internet vem em bits; tamanho de arquivo em bytes.
- **Modem:** aparelho que modula (transforma bits em ondas) e demodula (ondas em bits).
- **Banda (bandwidth):** a faixa de frequências que o meio suporta; define quantos dados cabem. Como a largura de uma estrada.
- **Multiplexação (mux):** juntar várias conversas num mesmo cabo e separar do outro lado (demux).
- **Comutação de circuito:** fechar um canal exclusivo entre dois pontos (ligação telefônica antiga).
- **Comutação de pacotes:** quebrar dados em pacotes com endereço, que dividem o mesmo canal com outros, como encomendas do correio.
- **Datagrama/pacote:** a menor unidade transmitida, como um bloco num disco.
- **ACK / NAK:** "recebi ok, manda o próximo" / "veio estragado, manda de novo".
- **Stateless:** sem sessão presa; cada pacote se vira sozinho.
- **Par trançado:** fios enrolados para cancelar interferência.

## Ligações
- [Akitando] #122 - Detecção e Correção de Erros (parte 2): https://akitaonrails.com/2022/07/13/akitando-122-detecao-e-correcao-de-erros-introducao-a-redes-parte-2/
- [Akitando] #123 - Como sua Internet Funciona (parte 3): https://akitaonrails.com/2022/07/23/akitando-123-como-sua-internet-funciona-introducao-a-redes-parte-3/
- Cartão `akitando-080.md` (bits, bytes, hexadecimal)
