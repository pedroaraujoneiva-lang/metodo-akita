# [Akitando] #97 - Só Precisamos de 640 kB de Memória? | 16-bits até 64-bits!

- **Fonte:** https://akitaonrails.com/2021/05/13/akitando-97-so-precisamos-de-640-kb-de-memoria-16-bits-ate-64-bits/ · vídeo https://www.youtube.com/watch?v=cTVXKfYOYxo
- **Data:** 13/05/2021 · **Tipo:** transcrição Akitando #97
- **Situação em 2026:** Atemporal · Os truques do DOS são história, mas os conceitos (endereçamento, bancos/páginas, memória virtual, swap, NX/DEP, ASLR) valem em qualquer sistema atual.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
De mappers do Nintendinho a EMS/XMS no DOS, PAE nos 32 bits e 64 bits hoje, a história da memória é a mesma ideia repetida (janelas e páginas sobre um espaço de endereços limitado), e entender isso, mais memória virtual, swap, NX e ASLR, impede você de tratar otimização de memória como astrologia.

## Quando a LLM deve consultar este cartão
- Servidor ou app ficando lento por falta de RAM (swap, page faults).
- Dimensionar memória de servidor/VM/container.
- Rodar software antigo de 32 bits (limite de ~4 GB por processo).
- Discussões de segurança: estouro de buffer, DEP/NX, ASLR.
- Escolher alocador de memória (jemalloc, tcmalloc) em serviço de alto desempenho.
- Explicar ao PM o que é memória virtual e cache.

## Regras práticas
1. Programadores sempre enchem a memória disponível ("640 KB bastam" nunca se sustenta). Dimensione com folga e monitore. [A]
2. Quando a RAM acaba, o sistema joga páginas em disco (swap) e fica muito mais lento em vez de travar. Lentidão súbita com disco trabalhando = provável falta de memória. [A base · D diagnóstico]
3. Cache (Redis, Memcached) é a mesma troca da memória virtual: guardar em lugar rápido o que é muito usado. [A]
4. Processo de 32 bits enxerga no máximo ~4 GB (no Windows, 2 GB por padrão para o programa). Para dados grandes, use 64 bits. [A]
5. Não confie em endereços fixos: proteções como NX/DEP (memória de dados não executa) e ASLR (endereços aleatórios) existem porque malware explora endereços previsíveis. Mantenha-as ligadas. [A]
6. ASLR dificulta, não elimina ataques (vazamento de ponteiros quebra a proteção); é uma camada a mais. [A]
7. Use calculadora em modo programador para contas em hexadecimal. [A]
8. Memória não é uma lista linear simples; antes de propor otimização, entenda como o programa usa memória (alocador, páginas, fragmentação). [A]
9. Reuso criativo de recursos (Super Mario reusa tiles com outra paleta: nuvem vira arbusto) é uma forma legítima de economizar. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Programar hoje é muito mais fácil que nos anos 80-90 | Endereços sobrando, SO gerencia memória | 2021 | Sim |
| Segmento:offset da Intel foi "gambiarra tirada da bunda" | Fórmula arbitrária, endereços ambíguos | Histórico | Opinião; foi um compromisso de custo [C] |
| Windows 95 encerrou a era da caça a kilobytes | APIs de 32 bits e memória virtual | Histórico | Sim |
| Programadores tratam memória como astrologia | Discutem otimização sem entender o mecanismo | 2021 | Sim |
| Ninguém vai usar 2^64 bytes tão cedo | Custaria centenas de bilhões | 2021 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Mesen | Emulador/depurador de NES | Estudo | — | Windows/Linux | Ativo |
| MS-DOS, HIMEM.SYS, EMM386, QEMM | Gerenciar memória no DOS | Só retro/DOSBox | — | DOS | Obsoletos |
| DOSBox / FreeDOS | Rodar software DOS | Programas e jogos antigos | — | Qualquer | Ativos |
| PAE | Mais de 4 GB em CPU 32 bits | — | — | Windows/Linux 32 bits | Obsoleto na prática |
| NX bit / DEP | Impedir execução de dados | Sempre ligado | — | Todos os SO modernos | Atual |
| ASLR | Endereços aleatórios | Sempre ligado | — | Todos os SO modernos | Atual |
| Redis / Memcached | Cache em memória | Acelerar leituras repetidas | Como única fonte de verdade de dados importantes [C] | Linux | Atuais (Redis mudou de licença em 2024; Valkey é o fork aberto) [C] |
| tcmalloc, jemalloc, Scudo | Alocadores de memória | Serviços com muita alocação | App comum (padrão basta) [C] | Linux/Android | Atuais |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "quanta memória o servidor precisa?", ele mediria o uso real e daria folga, lembrando que uso sempre cresce. [A/D]
- Se o sistema ficar lento sem motivo claro, ele olharia swap e page faults antes de reescrever código. [D]
- Se alguém propuser desligar proteções de memória por desempenho, ele recusaria. [D]
- Se aparecer discussão de otimização "no chute", ele pediria entendimento do mecanismo e medição. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a linha histórica e os conceitos.
- **Complemento:** em 2026 o equivalente prático para o PM é limite de memória em containers (Docker/Kubernetes): processo que passa do limite é morto (OOM), não "fica lento". Defina limites e monitore. [C]
- **Complemento:** linguagens com segurança de memória (Rust, Go, Java, C#) eliminam a maioria dos estouros de buffer que motivaram NX e ASLR. [C]

## Correções
| No original | Correto |
|---|---|
| Pilha do NES vai de 0x01A0 a 0x01FF (95 bytes) | A página da pilha do 6502 é 0x0100-0x01FF (256 bytes); o jogo pode usar só parte dela |
| 2^20 "dá 1024 bytes ou 1 megabyte" | 2^20 = 1.048.576 bytes = 1 MiB |
| Endereços acima de 0x9FFFF davam a volta | A volta (wrap) acontecia acima de 0xFFFFF (1 MB); 0xA0000-0xFFFFF era área reservada |
| 40 bits de endereço = "exato 1 petabyte" | 2^40 = 1 terabyte (TiB); 1 PiB é 2^50 |
| CPUs de 64 bits são "capadas em ~40 bits" | x86-64 usa 48 bits de endereço virtual (57 com paginação de 5 níveis); físico varia de 39 a 52 bits conforme o chip [C] |
| PAE dá endereços de 40 bits | PAE original: 36 bits (até 64 GB) |
| Tabela de páginas é "uma B-Tree" | É uma árvore de vários níveis (radix tree), não B-Tree |
| Opção de boot "/3" | `/3GB` |
| ASLR escolhe entre 256 posições | Vale para imagens no Windows 32 bits; em 64 bits a aleatoriedade é muito maior |
| AMD "Epic" | EPYC |

## Termos explicados para o PM
- **Espaço de endereços:** quantas "gavetas numeradas" de memória a CPU consegue apontar.
- **Banco/página/mapper:** truque de trocar qual bloco de memória aparece numa janela fixa, como virar páginas de um livro.
- **Memória virtual:** cada programa acha que tem a memória toda só para ele; o SO traduz para a memória real.
- **Swap / page fault:** quando falta RAM, partes vão para o disco; buscá-las de volta é o "page fault" (lento).
- **Modo real / protegido:** antigo (todos veem tudo) x moderno (cada programa isolado).
- **NX / DEP:** marca áreas de dados como "não executável".
- **ASLR:** embaralha onde as coisas ficam na memória a cada execução.
- **Alocador:** a parte do sistema que entrega e recolhe pedaços de memória para o programa.

## Ligações
- Akitando #80 (6502, endereços): https://akitaonrails.com/2020/06/04/akitando-80-o-guia-hardcore-de-introducao-a-computacao/
- Akitando #93 (stack, heap, memória virtual): https://akitaonrails.com/2021/03/06/akitando-93-hello-world-como-voce-nunca-viu-entendendo-c/
- Akitando #87 (32/64 bits, registradores): https://akitaonrails.com/2020/11/27/akitando-87-turing-complete-emuladores-e-o-chip-arm-m1/
- Akitando #101 (armazenamento): https://akitaonrails.com/2021/07/06/akitando-101-tudo-que-voce-queria-saber-sobre-dispositivos-de-armazenamento/
