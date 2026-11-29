# Começando com Blender

- **Fonte:** https://akitaonrails.com/2017/06/21/comecando-com-blender/
- **Data:** 21/06/2017 · **Tipo:** post (guia de primeiros passos, anotações para si mesmo)
- **Situação em 2026:** Datado · Blender 2.78/2.79 mudou muito (2.80 trouxe nova interface, seleção com botão esquerdo por padrão e Eevee; Filmic virou padrão e depois AgX no 4.x; tiles do Cycles X mudaram); os conselhos de aprender com tutoriais estruturados, pensar como fotógrafo e usar PBR continuam.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Blender rivaliza ferramentas comerciais, mas não se aprende explorando a interface: faça uma série de tutoriais para iniciantes, ajuste os padrões (Cycles, gestão de cor Filmic, GPU) e estude fotografia e materiais PBR.

## Quando a LLM deve consultar este cartão
- O PM quer criar renders 3D, mockups de produto ou animações.
- Escolher ferramenta 3D gratuita.
- Configurar GPU para renderização.
- Aprender ferramenta complexa fora da área de origem.

## Regras práticas
1. Para ferramentas com interface densa (Blender), comece por uma série estruturada de tutoriais (Blender Guru para iniciantes) e um cheat sheet de atalhos; explorar sozinho não funciona. [A]
2. Use mouse de 3 botões e, se possível, teclado numérico. [A]
3. Ajuste padrões ruins antes de trabalhar: motor Cycles, gestão de cor Filmic, renderização por GPU (CUDA), resolução 100%. [A] (Em versões atuais vários desses já são padrão. [C])
4. Tamanho de tile: menor para muitos núcleos de CPU, maior para GPU. [A] (Cycles X, desde 3.0, mudou isso. [C])
5. Render bom exige noções de fotografia: distância focal, profundidade de campo, abertura (f-stop), regra dos terços. [A]
6. Para materiais realistas, use PBR e o Principled Shader. [A]
7. Escreva notas para o "eu do futuro" quando aprender algo que usará com intervalos longos. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Blender é maravilha do open source, rivaliza Maya/RenderMan | Curtas-metragens da comunidade | 2017 | Sim, ainda mais em 2026 [C] |
| Usabilidade de gráficos difere da de programadores | Atalhos e opções como Vim/Emacs | 2017 | Sim |
| Touchpad e mouse do Mac são inúteis no Blender | — | 2017 | Em grande parte |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Blender (Cycles, Principled Shader) | Modelagem, render, animação 3D | 3D gratuito e profissional | — | Linux/Windows/macOS | Atual (4.x) [C] |
| filmic-blender (OCIO) | Gestão de cor | 2017 | — | Todos | Embutido; AgX padrão no 4.x [C] |
| optirun + CUDA | Render na GPU NVIDIA híbrida | 2017 | — | Linux | Use `prime-run`; OptiX para RTX [C] |
| RenderMan, Maya, Substance, Unreal, Unity | Referências/integrações | — | — | — | Atuais |

## Receitas e comandos
```bash
env OCIO=/usr/share/blender/2.78/datafiles/filmic-blender/config.ocio blender   # 2017
optirun ~/bin/filmic-blender                                                     # 2017
```

## Como o Akita decidiria (heurísticas)
- Se o PM quiser aprender uma ferramenta complexa, ele indicaria um curso/série estruturada primeiro, depois prática. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** aprender com série estruturada, fotografia como base, PBR.
- **Atualização:** comece pela série "Donut" atual do Blender Guru (versões 4.x); muitos ajustes deste post já são padrão. [C]

## Termos explicados para o PM
- **Render:** gerar a imagem final a partir da cena 3D.
- **PBR:** materiais que imitam a física real da luz.
- **Gestão de cor (Filmic/AgX):** conversão que deixa luz e cor com aparência natural.

## Ligações
- Do MacBook Pro para o Dell XPS: Arch Linux para Usuários Criativos · https://akitaonrails.com/2017/01/31/do-macbook-pro-para-o-dell-xps-arch-linux-para-usuarios-criativos/
- [Akitando] #62 - Aprendendo "Fotografês" · https://akitaonrails.com/2019/09/26/akitando-62-aprendendo-fotografes-brinquedos-de-miami/
