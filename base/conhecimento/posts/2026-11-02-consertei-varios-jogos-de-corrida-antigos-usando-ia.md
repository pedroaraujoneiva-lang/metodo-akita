# Consertei vários jogos de corrida antigos usando IA: Colin McRae 1, 3, 4, Sega Rally Revo e Outrun 2006, até a trilogia Screamer

- **Fonte:** https://akitaonrails.com/2026/11/02/consertei-varios-jogos-de-corrida-antigos-usando-ia/
- **Data:** 02/11/2026 · **Tipo:** relato técnico (engenharia reversa + IA)
- **Situação em 2026:** Atual · mostra como ele trabalha com agentes de IA em 2026: ferramentas antigas (Wine, DXVK, dgVoodoo, DOSBox, Ghidra) operadas por LLM, com ele decidindo e revisando; padrão de "launcher" e SDK reutilizável.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Em vez de recompilar jogos antigos (meses), ele fez launchers que "religam o jogo nas bordas" (gráfico, entrada, arquivos, tela) usando Wine/DXVK/dgVoodoo/dosbox e engenharia reversa assistida por IA; extraiu o que se repetia num SDK e passou a criar cada launcher novo em 4–5 horas com um agente seguindo um playbook.

## Quando a LLM deve consultar este cartão
- Rodar software antigo de Windows/DOS em sistemas modernos (Linux/Windows).
- Decidir entre reescrever, recompilar ou "embrulhar" um sistema legado.
- Organizar trabalho com agentes de IA (o humano decide, o agente executa e mede).
- Extrair código repetido de vários projetos para uma biblioteca/SDK com CI.
- Usar IA para gerar arte/texturas com validação.

## Regras práticas
1. Para legado, comece pelo menor esforço que resolve: um wrapper/launcher que corrige as interfaces envelhecidas, antes de decomp/recomp (meses). [A]
2. Nunca modifique o original: trabalhe numa cópia privada (hard links para dados grandes quando no mesmo disco), identifique o executável por hash/assinatura e recuse versões desconhecidas. [A]
3. Confira cada patch binário byte a byte antes de escrever e valide o resultado pelo hash. [A]
4. Reaproveite o que a comunidade já construiu (Wine, DXVK, dgVoodoo, dosbox-staging, gamescope, patches de fãs) e só faça engenharia reversa onde não há ferramenta. [A]
5. Respeite licenças: código sem licença → reimplementação clean room a partir de especificação, por quem não viu o original, com crédito ao autor da descoberta. [A]
6. "A versão nova nem sempre é a melhor": fixe versões testadas de dependências (dgVoodoo 2.80, Wine 11.20) e empacote junto (AppImage). [A]
7. Antes de caçar bug, elimine fatores do ambiente (um controle virtual de outro script o fez caçar um bug inexistente). [A]
8. Quando o mesmo código aparece em vários projetos, extraia para um SDK com testes que garantam consistência (ex.: interface e `--help` gerados da mesma tabela) e checagens de CI (ex.: imports do executável). [A]
9. Escreva o SDK/playbook para ser usado por um agente, com pontos de checagem onde o humano revisa. [A]
10. Com IA gerativa, valide sempre: o upscaler clássico inventou texturas; o modelo de imagem trocou números e letras; regra: melhor de três tentativas, conferência por modelo de visão e comparação com o original; se falhar, mantenha o original. Métodos determinísticos para arte chapada. [A]
11. Seja honesto sobre o que não foi testado (Windows nativo) e peça contribuições com dados (SHA-256, log). [A]
12. Física amarrada ao fps: não destrave o fps sem entender o relógio do jogo. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Com LLMs operando ferramentas antigas, portar um jogo virou trabalho de horas, não semanas | 8 launchers em ~2 dias de calendário | 2026 | Relato com números do git |
| O LLM executa e mede; ele decide o que vale consertar e reconhece estratégia errada | Divisão de papéis | 2026 | Atual |
| Abandonware morre porque as pessoas desistem da configuração manual | — | 2026 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Wine 11.x | API do Windows no Linux | Apps Windows | — | Linux | Atual |
| DXVK / dgVoodoo 2 | Direct3D → Vulkan / APIs antigas → D3D11/12 | Jogos antigos | Versões não testadas | Linux/Windows | Atual |
| dosbox-staging (modificado) | DOS + Voodoo | Jogos DOS | — | Linux/Windows | Atual |
| gamescope (FSR, NIS) | Compositor/escalonamento | Linux | — | Linux | Atual |
| vkBasalt + LUT | Correção de cor | Linux | — | Linux | Atual |
| Rust + egui, lld | Launchers, linkagem | Projetos dele | GNU ld 2.47 quebrava imports | Todos | Atual |
| AppImage | Empacotar com dependências | Distribuir no Linux | — | Linux | Atual |
| REA (ferramenta dele), Ghidra, winedbg, xdelta | Engenharia reversa | Achar funções e formatos | — | — | Atual |
| Gemini 3.1 Flash Image, Real-ESRGAN | Upscale/redesenho de texturas | Com validação | Sem validação | — | Atual |
| innoextract, Steam Runtime libs | Instalar/rodar sem instalador quebrado | Casos específicos | — | Linux | Atual |

## Receitas e comandos
```bash
chmod +x CMR4Launcher-*-x86_64.AppImage && ./CMR4Launcher-*-x86_64.AppImage   # Linux
```
- Fluxo do SDK: `rea-launcher-sdk` → script `new-launcher` → agente pesquisa fixes, faz RE, escreve código → humano revisa nos checkpoints. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM tem um sistema legado que "quase funciona", ele embrulharia e corrigiria as bordas antes de reescrever. [D]
- Se o PM vai usar IA para gerar conteúdo, ele exigiria validação automática e fallback para o original. [A]
- Se três projetos repetem o mesmo código, ele extrairia um SDK com CI. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** cópia privada, verificação por hash, reuso de ferramentas, clean room, validação de IA, SDK com playbook para agentes.
- **Concordo em parte:** "horas por jogo" pressupõe alguém experiente revisando; para um iniciante, os pontos de checagem são justamente onde o tempo vai. [C]
- **Discordo / alternativa:** nada técnico. Atenção legal: só com cópias próprias do jogo (ele exige isso). [A]

## Correções
Nenhuma relevante.

## Termos explicados para o PM
- **Abandonware:** software que ninguém mais vende nem suporta.
- **Decomp/recomp:** reconstruir o código-fonte / traduzir o binário para código nativo.
- **Launcher/wrapper:** programa que prepara o ambiente e inicia o original com correções.
- **Clean room:** reescrever algo a partir só da especificação, sem ver o código original.
- **Hor+:** widescreen que mostra mais cenário dos lados em vez de esticar.

## Ligações
- Tudo que Precisa Saber Sobre Retro-Gaming (2025)
- [Akitando #98] CPUs e GPUs (Wine/DXVK/Proton) (2021)
- [Akitando #81] Super Mario (engenharia reversa) (2020)
