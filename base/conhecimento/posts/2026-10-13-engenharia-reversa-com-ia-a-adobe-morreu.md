# Engenharia Reversa com IA: a Adobe morreu?

- **Fonte:** https://akitaonrails.com/2026/10/13/engenharia-reversa-com-ia-a-adobe-morreu/
- **Data:** 13/10/2026 · **Tipo:** análise
- **Situação em 2026:** Atual · avalia a onda de clones/ports com IA (out/2026); a história e o ferramental de engenharia reversa são atemporais.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
A IA acelerou o trabalho braçal da engenharia reversa (disciplina de 40 anos com ferramentas maduras), sobretudo no retrô, onde o binário é pequeno, documentado e parado; clones de produtos vivos (PhotoCraft) são alpha bonito no print, o REA é caixa de ferramentas para quem já sabe usar Ghidra, e o que vale dinheiro hoje (SaaS, nuvem, ciência de cor, contratos) nem binário tem.

## Quando a LLM deve consultar este cartão
- PM quer "clonar" um produto existente ou "copiar uma funcionalidade de outro app" com IA.
- Estimar custo/viabilidade de reescrever um sistema grande com agentes.
- Analisar um app/binário (APK, Electron, .NET) para entender o que ele faz.
- Questões legais de engenharia reversa e licenças de terceiros.

## Regras práticas
1. Reescrita grande com agentes só é viável com: o código original como referência, uma suíte de testes como oráculo, alguém que conhece o sistema pilotando, e orçamento (Bun: 535 mil linhas Zig → Rust em 11 dias, 64 agentes, ~US$ 165 mil). Tire qualquer um e o custo dispara. [A]
2. Clonar produto vivo é mirar alvo móvel; o valor migra (Office/.doc levou 10+ anos e o mercado já tinha mudado para SaaS). [A]
3. Sem binário não há o que desmontar: em SaaS, só dá para reescrever olhando a interface. [A]
4. Conhecimento de domínio que não está no treino (ciência de cor, CMYK, perfis de câmera e lente) e propriedade licenciada (Pantone, SDKs de câmera) não se "adivinha" com agente. [A]
5. Para analisar app Android: descompactar o APK e rodar JADX nos `.dex`; o resultado serve para análise estática, não para recompilar; código nativo (`.so`) quase não descompila legível. [A]
6. Use LLM em engenharia reversa como camada sobre o decompilador clássico (nomear variáveis, explicar funções); refinamento por LLM pode até "sumir" com bugs (fidelidade caiu de 74% para 62% num estudo). [A]
7. Ferramentas tipo REA (MCP sobre Ghidra/IDA/JADX/Frida) consomem muito contexto (catálogo de 2,3 MB; 300 mil tokens numa análise); orce tokens. [A]
8. Respeite limites legais: fair use para interoperabilidade (Sega v. Accolade, Sony v. Connectix), sala limpa, nunca quebrar DRM/anticheat/licença; ports exigem que o usuário forneça a própria ROM. [A]
9. "Daqui a dois anos o token custa nada": a fronteira ficou só 1,2-3× mais barata em 3,5 anos; o que cai 5-10×/ano é o custo de uma qualidade fixa; barato não é trivial. Planeje com a ferramenta atual. [A]
10. Não julgue pelo print: interface parecida esconde motor imaturo ("réplica de Ferrari sobre Fusca"). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| A Adobe não morreu | ~40 mi de assinantes; features que vendem rodam na nuvem; GIMP levou 30 anos e ainda não edita em CMYK | out/2026 | Sim |
| PhotoCraft é alpha com 800+ issues | limite de textura 8K, 800 MB para 12 MP, cor rudimentar, PSD errado | out/2026 | Datado (pode evoluir) |
| REA é bom, mas não clona programas | o próprio repositório diz isso | v6.4 | Sim |
| Retrô anda rápido por ser pequeno, documentado e parado | SM64 8 MB vira ~135 mil linhas de C | — | Sim |
| Consoles modernos são PCs; ports traduzem SO e GPU | PS4/PS5/Xbox x86; PS3/Xbox 360 PowerPC são os difíceis | — | Sim |
| "Slopcomps" geram briga na comunidade | devs de recomps manuais vs ports gerados | — | Fato citado |
| Programador não morreu | reescrever o Bun precisou do autor do Bun | — | Sim |
| 81,5% das contribuições no GitHub são privadas | modelos nunca viram o código que importa | Octoverse 2025 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ghidra | Disassembler/decompilador aberto (NSA) | Engenharia reversa | — | Qualquer | Atual |
| IDA Pro, Binary Ninja, radare2/Cutter | Disassemblers | Profissional | — | — | Atual |
| x64dbg, WinDbg, GDB, Frida | Depuração/instrumentação | — | — | — | Atual |
| JADX, ILSpy | Android / .NET | Análise de apps | — | — | Atual |
| REA | MCP sobre ferramentas de RE para agentes | Quem já sabe RE | Esperar clone automático | Node 22.19+ | Instável |
| PhotoCraft & cia. | Clones de Adobe em Rust | Experimentar | Trabalho profissional | — | Alpha |
| shadPS4, Azimuth, RPCS3, Xenia | Emuladores/ports | — | — | — | Atual |
| Immich | Alternativa self-hosted ao Google Photos | Pessoa/família | — | Servidor próprio | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "copia essa funcionalidade do app X", ele avaliaria se há referência, oráculo e conhecimento de domínio; sem isso, reimplementaria a partir de requisitos próprios. [A/D]
- Se o PM perguntar quanto custa reescrever o sistema legado com IA, ele perguntaria primeiro se há testes e quem conhece o sistema. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a análise de custo e os pré-requisitos (referência, oráculo, piloto).
- **Concordo em parte:** clones podem ser suficientes para usuários com necessidades simples (crop, camadas); "não substitui o profissional" não significa "inútil". [C]
- **Discordo / alternativa:** nada.

## Termos explicados para o PM
- **Engenharia reversa:** descobrir como um programa funciona a partir do binário.
- **Disassembler / decompilador:** transformam código de máquina em assembly / em algo parecido com C.
- **Sala limpa (clean room):** reimplementar só a partir de especificação, sem ver o código original.
- **Recompilação estática:** traduzir o código de uma máquina para outra antes de rodar.
- **SaaS:** software usado pela internet, rodando no servidor do fornecedor.
- **CMYK / perfil ICC:** modelo de cor de impressão / descrição de como um dispositivo reproduz cor.

## Ligações
- Fable 5 analisando TikTok, Clash of Kings e gov.br: https://akitaonrails.com/2026/07/08/fable-5-analisar-codigo-tiktok-clash-of-kings-govbr-fingerprint/
- Cartões 2026-09-28 (limites), 2026-09-07 (NES→SMS), 2026-10-12 (síntese).
