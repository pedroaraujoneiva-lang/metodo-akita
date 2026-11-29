# Tudo que Precisa Saber Sobre Retro-Gaming

- **Fonte:** https://akitaonrails.com/2025/09/14/tudo-que-precisa-saber-sobre-retro-gaming/
- **Data:** 14/09/2025 · **Tipo:** guia (hardware + software)
- **Situação em 2026:** Atual · ele mesmo avisa que "vai envelhecer mal": modelos e emuladores mudam rápido. Os critérios de escolha (tela, ergonomia, Linux × Android, FPGA × software) duram mais.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Não existe um portátil bom para tudo: escolha pelo tamanho de tela, ergonomia e sistemas que quer jogar (Linux leve até PS1; Android potente até Switch, porém chato de configurar; PC portátil para jogos modernos; FPGA para fidelidade), use RetroArch + um front-end, e pergunte a reviewers especializados, não a ele.

## Quando a LLM deve consultar este cartão
- Escolher console portátil de emulação ou montar retrogame.
- Explicar emulação por software × FPGA, RetroArch × "cores", front-ends.
- Sincronizar arquivos/saves entre aparelhos.
- Avaliar especificações (tela, resolução, SoC) contra o uso real.

## Regras práticas
1. Defina o teto de sistemas antes de comprar: aparelhos Linux baratos (Allwinner H700/A133P) rodam bem até PS1; acima disso, Android com Snapdragon ou PC portátil. Querer um aparelho para tudo é o erro. [A]
2. Tela importa mais que especificação no papel: 3,5" é o ponto ideal dele entre portabilidade e visibilidade; 1280×960 já é pouco para 16 bits em diante; telas minúsculas (2,8") só para Game Boy. [A]
3. Ergonomia: se precisa de analógicos (N64, PSP, FPS), use formato horizontal (Switch/Xbox); analógicos em portátil vertical/clamshell ficam ruins. Mãos pequenas sofrem com aparelhos muito pequenos. [A]
4. Custo-benefício: não pague por alumínio/estética quando a performance não acompanha (RG477M, Pocket DMG). Odin 2 / Retroid Pocket 5 são os de melhor valor no Android potente. [A]
5. Android é muito mais chato de configurar emuladores que Linux; siga um guia completo (Retro Game Corps). Sistemas Linux prontos (OnionOS, Knulli, MinUI, Surwish) já vêm com RetroArch configurado. [A]
6. Troque o sistema de fábrica por um open source melhor (OnionOS no Miyoo Mini). [A]
7. RetroArch é front-end, não emulador; os "cores" são os emuladores. Por cima, um front-end bonito (EmulationStation, Daijisho) com metadados do ScreenScraper. Alguns emuladores são melhores instalados à parte. [A]
8. FPGA (Analogue Pocket) recria o hardware e reduz latência; a maioria não nota diferença para um bom emulador. Para arcades, use romsets compatíveis com o emulador. [A]
9. Para dual screen (DS/3DS), o melhor é o aparelho original. [A]
10. Smartphone + controle (Razer Kishi) já resolve retro-gaming sem comprar outro aparelho. [A]
11. Sincronize saves com Syncthing (um "mini-Dropbox" entre seus dispositivos) ou troque o microSD. [A]
12. Não peça a um influenciador para escolher por você; consulte reviewers especializados e decida. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Anbernic RG35XX SP é a recomendação principal | 3,5", clamshell, apoia na palma, até PS1 | 2025 | Sim (modelo pode ser substituído) |
| TrimUI Brick é dos mais plug-and-play | Tela ótima, SD pronto | 2025 | Sim |
| Ayn Odin 2 é o melhor custo-benefício potente | Snapdragon 8 Gen 2, 6" 1080p, ~US$ 300 | 2025 | Odin 3 lançado depois [C] |
| ROG Ally X é o PC portátil preferido; Steam Deck ainda é o melhor custo-benefício | — | 2025 | Opinião |
| Windows 11 é dos piores SOs para portátil | Interface ruim no formato | 2025 | Opinião comum; Xbox Ally melhora isso |
| Ryujinx é o emulador de Switch favorito | Yuzu fechou | 2025 | Ryujinx também foi encerrado em out/2024 pelo autor; forks continuam [C, conferir] |
| Retro Game Corps (Russ) é "o único canal que você precisa" | Reviews completos | 2025 | Recomendação |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Anbernic RG35XX SP / TrimUI Brick / Miyoo Mini Plus | Portáteis Linux baratos | Até PS1/GBA | PSP pra cima | Linux | Atuais |
| Ayn Odin 2, Retroid Pocket 5, Ayaneo Pocket DMG | Android potentes | PSP, PS2, GameCube, Switch | Quem não quer configurar | Android | Atuais |
| Analogue Pocket (openFPGA, Pocket Sync) | FPGA, cartuchos reais | Fidelidade, colecionador | Orçamento | FPGA | Atual |
| ROG Ally X, Legion Go, MSI Claw, Steam Deck, Bazzite | PC portátil | Jogos modernos | — | Windows/SteamOS/Bazzite | Atuais |
| RetroArch + cores; EmulationStation; Daijisho; ScreenScraper | Emulação e front-ends | Sempre | — | Todos | Atuais |
| OnionOS, Knulli, MinUI, Surwish, GammaOS | Sistemas para portáteis | Trocar o de fábrica | — | Linux | Atuais |
| DuckStation, PCSX2, PPSSPP, Dolphin, Cemu, melonDS, Azahar, Flycast, MAME/FBNeo, RPCS3, Xenia, xemu, shadPS4 | Emuladores | Conforme o sistema | RPCS3/Xenia/shadPS4 ainda instáveis | Vários | Atuais (estados variam) |
| Syncthing | Sincronizar pastas entre aparelhos | Saves, arquivos | — | Todos | Atual |
| Razer Kishi | Controle para celular | Usar o smartphone | Modelo incompatível | Android/iOS | Atual |
| R4, EZ-Flash, hShop, guia de hacks do 3DS | Rodar ROMs em hardware original | — | Pirataria é ilegal [C] | — | — |

## Receitas e comandos
- Fluxo sugerido: escolher aparelho → instalar sistema open source → RetroArch + front-end → configurar ScreenScraper → Syncthing para saves. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM quer um portátil "para tudo", ele diria que não existe e perguntaria quais sistemas quer jogar. [A]
- Se o PM quer simplicidade, aparelho Linux com sistema pronto; se quer potência, Android e aceitar a configuração. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** critérios de escolha, RetroArch/front-ends, Syncthing.
- **Concordo em parte:** especificações nas tabelas foram geradas com ChatGPT (ele avisa) e contêm erros (ver Correções); confira em fonte oficial antes de usar. [C]
- **Discordo / alternativa:** a LLM não deve orientar pirataria (hShop, ROMs); oriente para ROMs de jogos próprios, homebrew e lojas oficiais. [C]

## Correções
| No original | Correto |
|---|---|
| Seção "RG400M" com tabela do RG477M | A tabela é do RG477M (Dimensity 8300); o RG400M tem Unisoc T618, 4" 960×720 [C] |
| Miyoo Mini Plus com "~750×560" | A tela é 640×480; 750×560 é do Miyoo Mini v4 [C] |
| Ayaneo Pocket DMG "Snapdragon G3x Gen 2 com Adreno A32" e "mais potente que o Odin 2" | GPU é Adreno A32 (G3x Gen 2); desempenho é próximo ao do Snapdragon 8 Gen 2, não claramente superior [C, conferir] |
| Odin 2 "potência de um Switch 2" | Exagero; o Switch 2 tem GPU dedicada mais forte para jogos nativos [C] |
| Rog Ally X com "Z1 Extreme... Zen 4, até 5,10 GHz" | Z1 Extreme é Zen 4 com boost de até 5,1 GHz: correto; preço de R$ 15.000 é estimativa dele [C] |
| "Ambernic" | Anbernic |
| Emulador de 3DS "Lime3DS → Azahar" | Azahar é o sucessor que uniu Lime3DS e PabloMK7's Citra fork [C] |

## Termos explicados para o PM
- **Emulador:** programa que imita um console antigo.
- **Core (RetroArch):** um emulador empacotado para rodar dentro do RetroArch.
- **Front-end:** "vitrine" bonita que organiza os jogos e chama o emulador.
- **FPGA:** chip que se reconfigura para virar o circuito do console original.
- **SoC:** processador + gráfico num só chip (como em celulares).
- **Clamshell:** formato que dobra ao meio, como o Game Boy Advance SP.

## Ligações
- [Akitando #89] Introdução a Videogames e Emuladores (2020)
- [Akitando #81] Computadores com Super Mario (2020)
- [Akitando #134] Top 3 Distros (Batocera) (2022)
- Consertei vários jogos de corrida antigos usando IA (2026)
