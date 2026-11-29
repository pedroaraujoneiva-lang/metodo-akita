# [Akitando #89] Introdução a Videogames e Emuladores

- **Fonte:** https://akitaonrails.com/2020/12/22/akitando-89-introducao-a-videogames-e-emuladores/
- **Data:** 22/12/2020 · **Tipo:** transcrição Akitando #89
- **Situação em 2026:** Datado · a história dos consoles e as lições de arquitetura (CPU × RAM, CPU × GPU, assembly → C, estratégias de emulação) são atemporais; a lista de emuladores mudou (Citra e Yuzu foram encerrados em 2024; ver o cartão de 2025 sobre retro-gaming).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
A história dos consoles é a história de trade-offs de hardware: desempenho depende do conjunto (CPU + RAM), GPU é paralelismo em massa, compilador venceu o assembly, e emular ficou mais difícil a cada geração, levando de "emular chips" para "interceptar chamadas de alto nível".

## Quando a LLM deve consultar este cartão
- Explicar ao PM a diferença entre CPU e GPU (por que IA e gráficos usam GPU).
- Montar/especificar um PC: por que RAM lenta ou sem dual channel desperdiça a CPU.
- Decidir se vale escrever assembly ou otimizar na mão (resposta: quase nunca).
- Explicar estratégias de compatibilidade: emulação de baixo nível vs camada de tradução (HLE, WSL1, Wine).
- Recomendar emuladores (com cuidado: lista datada).

## Regras práticas
1. Desempenho não é só clock da CPU: pareie com RAM rápida e em dual channel; CPU nova com RAM lenta é desperdício. É por isso que a Apple solda a RAM ao lado do M1. [A]
2. Em 99,99% dos casos você não escreve assembly melhor que um compilador moderno. Escreva em linguagem de alto nível e deixe o compilador otimizar. [A]
3. Use GPU para tarefas simples repetidas sobre muitos dados independentes (pixels, vetores, matrizes); use CPU para lógica sequencial onde cada passo depende do anterior. [A]
4. Hardware difícil de programar perde mesmo sendo superior (Saturn, Cell do PS3): ergonomia para o desenvolvedor pesa na adoção de uma plataforma. [A + D]
5. Avalie uma plataforma pelo fim do ciclo, não pelo lançamento: os programadores levam anos para extrair o máximo do hardware. [A]
6. Para compatibilidade com um sistema complexo, considere traduzir chamadas de alto nível (HLE, como UltraHLE e WSL1) em vez de simular cada chip; é mais rápido, porém menos fiel. [A + D]
7. Otimizar para os casos mais importantes (Bleem: só Gran Turismo e FF7) pode vencer o "suporte a tudo" mal feito. [A]
8. Não perca tempo configurando MAME do zero; prefira pacote pré-configurado. RetroArch é a porta de entrada. [A]
9. Acima de PS2, emule em PC, não em Raspberry Pi. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| RISC é mais flexível que x86 porque melhorias vêm pelo compilador | Instruções simples; x86 carrega legado | 2020 (logo após o M1) | Em parte (ver leitura crítica) |
| Mega Drive tinha CPU melhor, mas paleta ruim | 68000 a ~7,6 MHz vs 65816 a 3,58 MHz | Histórico | Sim |
| Xbox Microsoft acertou com modo desenvolvedor | Reduz incentivo a hackear | 2020 | Sim |
| Jogos de Atari não envelheceram bem | Só nostalgia | Opinião | Opinião |
| Redream (pago) é o melhor emulador de Dreamcast | Estável e compatível | 2020 | Ainda bem visto; Flycast também [C] |
| Yaba Sanshiro para Saturn no Android | Rodou bem | 2020 | Conferir |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| RetroArch | Interface para vários emuladores ("cores") | Começar a emular | Quando precisa de configuração fina de um sistema | Windows, Linux, Android, RPi | Atual |
| Mesen, bsnes | NES, SNES | Precisão | — | Win/Linux | Atual |
| PCSX2 | PS2 | PC razoável | RPi | Win/Linux/Mac | Atual (melhorou muito) [C] |
| RPCS3 | PS3 | PC potente | Hardware fraco | Win/Linux/Mac | Atual, bem mais compatível [C] |
| PPSSPP | PSP (não Vita) | Celular/PC | — | Todos | Atual |
| Dolphin | GameCube/Wii | PC | — | Todos | Atual |
| Citra | 3DS | — | — | — | Encerrado em 2024 (forks existem) [C] |
| Cemu | Wii U | PC, com paciência para configurar | — | Win/Linux | Atual |
| Yuzu | Switch | — | — | — | Encerrado em 2024 após processo da Nintendo [C] |
| Yaba Sanshiro | Saturn | Android | — | Android | Conferir |
| Redream | Dreamcast | — | — | Todos | Atual |
| MAME | Arcades | Pacote pronto | Configurar do zero | Todos | Atual |
| UltraHLE, Bleem, Glide/nGlide | Marcos históricos | Estudo | — | Windows anos 90 | Histórico |

## Como o Akita decidiria (heurísticas)
- Se o PM quer acelerar um cálculo massivo e paralelo (imagem, IA), ele apontaria a GPU; se é lógica sequencial, a CPU. [D]
- Se o PM propõe otimizar em assembly, ele diria que o compilador faz melhor. [A]
- Se o PM vai montar uma máquina, ele olharia a RAM junto com a CPU. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** CPU × GPU, compilador × assembly, RAM como gargalo.
- **Concordo em parte:** "x86 não pode melhorar porque a instrução é impressa no chip". x86 moderno traduz instruções em micro-operações internas e também ganha com compiladores; a diferença RISC × CISC hoje está mais em eficiência energética e decodificação. O próprio Akita revisita isso em 2026 ("A Volta da Intel: ARM64 vs X86-64"). [C]
- **Discordo / alternativa:** o exemplo "desenhar botão" como instrução x86 é só ilustrativo; nenhuma CPU tem isso.

## Correções
| No original | Correto |
|---|---|
| PPSSPP emula PS Vita | Emula PSP (errata do Akita) |
| "7 megahertz significa 7 mil clocks por segundo" | 7 milhões de ciclos por segundo; a conta de "10 segundos por imagem" fica errada (seria ~11 ms), mas a lição (CPU sequencial é lenta para pixels) continua [C] |
| "Na quarta geração começamos a usar processadores de 32 bits" | Foi a quinta geração (PS1, N64, Saturn), como ele mesmo listou antes |
| Turbografx usa 65C02 a 7,6 MHz | Usa o HuC6280 (derivado do 65C02) a ~7,16 MHz [C] |
| "MMU ou memory management controllers" nos cartuchos | São os mappers (MMC = memory management controller) [C] |
| "Mugen 64" | Mupen64 |
| "PPSPP" | PPSSPP |

## Termos explicados para o PM
- **Emulador:** software que imita outro hardware.
- **HLE (emulação de alto nível):** em vez de imitar cada chip, traduz as funções que o jogo chama para equivalentes do PC.
- **GPU:** processador com centenas/milhares de núcleos simples para fazer a mesma conta em muitos dados de uma vez.
- **Shader:** programinha que roda na GPU.
- **Dual channel:** usar dois pentes de RAM em paralelo para dobrar a largura de banda.
- **RISC/CISC:** filosofias de CPU com instruções simples (ARM) ou complexas (x86).

## Ligações
- [Akitando #81] Aprendendo sobre Computadores com Super Mario (2020)
- [Akitando #98] A Longa História de CPUs e GPUs (2021)
- Tudo que Precisa Saber Sobre Retro-Gaming (2025)
- A Volta da Intel: ARM64 vs X86-64 (2026)
