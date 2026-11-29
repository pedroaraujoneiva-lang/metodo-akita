# Desafio pra IA: converter ROMs de NES pra Master System/SMS

- **Fonte:** https://akitaonrails.com/2026/09/07/desafio-pra-ia-converter-roms-de-nes-pra-master-system-sms/
- **Data:** 07/09/2026 · **Tipo:** post (estudo de caso técnico com agentes)
- **Situação em 2026:** Atual · projeto em andamento; a lição central (dar ao agente um oráculo que mede a realidade) é atemporal.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Tradução cega por LLM falha; o que destravou o recompilador estático NES→SMS foi um oráculo diferencial (emuladores comparando RAM, VRAM e frames contra o original) que dá ao agente feedback real, mais estudar um port feito à mão; ainda assim, as otimizações mais fundas exigem invariantes que só um humano conhece.

## Quando a LLM deve consultar este cartão
- Qualquer tarefa difícil, sem resposta conhecida, em que o agente precisa medir (desempenho, compatibilidade, migração, port).
- Planejar uma migração/conversão automática entre plataformas ou linguagens.
- Otimizar desempenho com agente.
- Explicar ao PM até onde a automação vai.

## Regras práticas
1. Dê ao agente um jeito de rodar o alvo de verdade e medir; um LLM que gera código no escuro erra feio, um que mede e reage "joga em outro nível". [A]
2. Monte um oráculo diferencial: compare o sistema novo com uma referência confiável, em camadas (função a função com estados aleatórios; execução inteira frame a frame com as mesmas entradas; saída visual). [A]
3. Otimize medindo: orçamento definido (ex.: 59.736 ciclos/frame), cada mudança validada pelo oráculo e medida; o perfil revela gargalos invisíveis no olho (loop de espera consumindo 23% da CPU). [A]
4. Quando empacar, dê ao agente uma implementação de referência feita por humano para estudar o que ela faz diferente. [A]
5. Os maiores ganhos costumam vir da representação dos dados e da convenção de chamada, não do que se ataca primeiro. [A]
6. "Gaste o recurso abundante para poupar o escasso" (aqui: ROM para comprar CPU, com tabelas pré-calculadas em tempo de build). [A]
7. Use a força nativa da plataforma alvo em vez de emular a de origem (interrupção de linha no lugar do truque de sprite-zero). [A]
8. Desconfie da conta ingênua: clock 2× maior não significa mais rápido (Z80 ~13 ciclos/instrução vs 6502 ~4). [A]
9. Falhe fechado: rota desconhecida dispara um trap em vez de rodar lixo. [A]
10. Automação como linha de base correta e lenta; otimização final no braço, jogo a jogo. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Traduzir instrução por instrução é o pior caminho | consenso NESdev; zero page, PPU vs VDP | — | Sim |
| Master System é superior ao NES | CPU/VDP/paleta de 16 cores; faltaram jogos pelo monopólio da Nintendo | opinião antiga dele | Opinião |
| O teto da automação são invariantes que só o humano sabe | ex.: "este X é sempre índice de objeto 0-6" | — | Sim |
| Usou Claude Fable e "GPT Astra" para estudar o port | — | set/2026 | Datado |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| nes-to-sms (Rust, 13 crates) | Recompilador estático 6502→Z80 | Retro-dev | — | — | Em andamento |
| WLA-DX | Assembler para gerar a ROM SMS | — | — | — | Atual |
| Mednafen | Emulador (com overclock) | Testes | — | — | Atual |
| Representação intermediária (IR) | Separar entender o código de gerar o novo | Tradutores/compiladores | — | — | Atemporal |
| Mappers NROM, UxROM (MMC1/MMC3 planejados) | Bank switching de cartucho | — | — | NES | Histórico |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir uma conversão/migração grande e automática, ele primeiro montaria a infraestrutura de comparação contra o original, depois o tradutor. [A]
- Se o desempenho estiver ruim, ele mediria por partes antes de otimizar e consultaria uma referência feita à mão. [A]
- Ele seria honesto sobre o que a máquina não consegue inferir. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** o oráculo diferencial é a melhor prática para qualquer migração (inclusive migrar sistemas de negócio: rodar o antigo e o novo com as mesmas entradas e comparar saídas). [C aplicação]
- **Concordo em parte:** nada.
- **Discordo / alternativa:** nada.

## Termos explicados para o PM
- **Recompilador estático:** programa que traduz o código de uma máquina para outra antes de rodar.
- **Oráculo:** fonte de verdade usada para conferir se o resultado está certo.
- **Teste diferencial:** rodar duas versões com as mesmas entradas e comparar.
- **Bank switching / mapper:** truque de trocar pedaços de memória visíveis para caber jogos maiores.
- **Orçamento de frame:** tempo máximo para desenhar uma tela a 60 por segundo.

## Ligações
- Akitando #81 Super Mario do jeito hardcore: https://akitaonrails.com/2020/06/18/akitando-81-aprendendo-sobre-computadores-com-super-mario-do-jeito-hardcore/
- Cartão 2026-09-28 (limites das LLMs: reproduzir o que existe) e 2026-10-13 (engenharia reversa com IA).
