# [Akitando] #116 - De 5 Tera a 25 Giga | Compressão de Dados e Multimídia

- **Fonte:** https://akitaonrails.com/2022/03/23/akitando-116-de-5-tera-a-25-giga-compressao-de-dados-e-multimidia/ · vídeo https://www.youtube.com/watch?v=j4a1SgUWh1c
- **Data:** 23/03/2022 · **Tipo:** transcrição Akitando #116
- **Situação em 2026:** Atemporal · RLE, Huffman, LZ77/Deflate, YUV/chroma subsampling, DCT/JPEG e quadros-chave + deltas continuam sendo a base; as opiniões sobre WebP/VP9 envelheceram (WebP, AVIF e AV1 hoje são comuns).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Um filme 4K cru teria ~5 TB; ele chega a ~25 GB empilhando técnicas: trocar RGB por YUV e jogar fora cor que o olho não vê (4:2:0), DCT + quantização (JPEG), RLE + Huffman, e só gravar diferenças entre quadros (H.264/H.265); formatos de consumo são ótimos para assistir e péssimos para editar.

## Quando a LLM deve consultar este cartão
- Escolher formato de imagem para site/app (JPEG, PNG, WebP, AVIF, GIF).
- Escolher formato de vídeo/áudio para entrega x edição.
- Compressão de respostas HTTP (gzip, brotli) e de arquivos (zip, 7z, zstd).
- Uploads de fotos de campo (ex.: fotos de serviço executado), relatórios com imagens pesadas.
- Calcular banda/armazenamento para vídeo (câmeras, streaming).
- Implementar compressão simples como exercício (RLE, Huffman, LZ77).

## Regras práticas
1. Ative compressão (gzip ou melhor) nas respostas do servidor web; toda página deveria vir comprimida. [A gzip · C brotli/zstd]
2. Foto para publicar: JPEG (lossy, ~20:1). Imagem com traço nítido, texto, transparência: PNG (lossless). Animação de meme: GIF (limite de 256 cores). [A] Em 2026, WebP/AVIF são aceitos em todos os navegadores e reduzem bem o peso; use-os em sites com `<picture>`/fallback. [C]
3. Não edite e salve JPEG repetidamente: cada salvamento perde mais qualidade. Edite a partir do original (RAW/PNG). [A]
4. Grave e edite em formato profissional/intra-frame (ProRes, DNxHR, RAW); entregue em formato de consumo (H.264/H.265 + AAC). [A]
5. Nunca descarte originais; armazenamento é barato. [A, também no #101]
6. Lossless (zip, PNG, FLAC) volta idêntico; lossy (JPEG, MP3, H.264) joga fora o que o olho/ouvido não percebe e não volta. Escolha conforme precisa do original ou não. [A]
7. Mais compressão = mais CPU e memória para comprimir/descomprimir; é troca. [A]
8. Para exportar vídeo final, HEVC (H.265) gera arquivos ~50% menores que H.264 com qualidade semelhante, ao custo de mais processamento. [A]
9. Conecte computador à TV em modo PC/Game (4:4:4); em 4:2:0 o texto fica borrado. [A]
10. Para streaming, o arquivo precisa poder ser baixado mais rápido do que é assistido (bitrate < banda). [A]
11. Compressão transparente no disco: ele acha que não compensa (ver crítica no #103). [A]
12. Estude matemática onde ela importa: Fourier/DCT são o núcleo de processamento digital (recomenda 3Blue1Brown). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Usa PNG para tudo e JPEG para fotos; não vê vantagem em WebP | WebP só ~25% melhor que PNG; adoção baixa, Photoshop precisava de plugin | 2022 | Datado: WebP/AVIF têm suporte universal e economia grande em fotos web [C] |
| WebM, VP8, VP9 "não se tornaram populares" | — | 2022 | Incorreto: o YouTube usa VP9 e AV1 em larga escala [C] |
| H.265 é o caminho para exportar | 50% menor | 2022 | Sim; AV1 é a alternativa aberta [C] |
| Codecs de consumo são péssimos para editar | Deltas entre quadros e 4:2:0 | Atemporal | Sim |
| Compressão no NTFS não compensa | Disco é barato | 2022 | Em parte (ver #103) |
| Nomenclatura de vídeo/áudio é "uma bosta" | Vários nomes para a mesma coisa | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| RLE, Huffman, LZ77/LZ78/LZW/LZSS/LZMA, Deflate | Algoritmos de compressão lossless | Estudo; via bibliotecas | Implementar próprio em produção | Qualquer linguagem | Atuais (+ zstd, brotli) [C] |
| ZIP, RAR, 7z, gzip | Formatos de arquivo comprimido | ZIP para troca; gzip na web | — | Todos | Atuais |
| JPEG | Fotos (lossy) | Publicação | Edição repetida, texto | Todos | Atual |
| PNG / APNG | Imagens lossless, transparência | Ícones, telas, gráficos | Fotos grandes | Todos | Atual |
| GIF | Animações simples | Memes | Qualquer coisa com muitas cores | Todos | Ainda usado; vídeo curto MP4/WebP animado é mais leve [C] |
| WebP / AVIF | Imagens web modernas | Sites | — | Navegadores | Suporte universal [C] |
| YUV/YCbCr 4:4:4, 4:2:2, 4:2:0; Rec. 709 | Representação de cor em vídeo | — | — | — | Atual (Rec. 2020/HDR também) [C] |
| H.264/AVC, H.265/HEVC | Vídeo de consumo | Entrega | Edição | Todos | Atuais; AV1 crescendo [C] |
| ProRes, DNxHR, CineForm, REDCODE | Vídeo profissional | Gravação/edição | Entrega final | — | Atuais |
| MP3, AAC / FLAC, WAV, AIFF | Áudio lossy / lossless | Consumo / master | — | — | Atuais (Opus é comum na web) [C] |
| Premiere, DaVinci Resolve | Edição não linear (NLE) | Vídeo | — | Win/Mac/Linux (Resolve) | Atuais |

## Receitas e comandos
- RLE: `AABCDDDDEFFFFFGGGH` → `A2B1C1D4E1F5G3H1`. [A, completado]
- Huffman: monte árvore juntando os dois menos frequentes; esquerda = 0, direita = 1; letras frequentes ficam com códigos curtos. [A]
- LZ77: "um tigre, dois tigres, três tigres" → "um tigre, dois <12,5>s, três <25,5>s" (volta N, copia M). [A]
- Pipeline JPEG: RGB → YCbCr 4:2:0 → blocos 8×8 → DCT → quantização (o "slider de qualidade") → zigue-zague → RLE → Huffman. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para guardar fotos e vídeos de campo, ele guardaria os originais e geraria versões comprimidas para exibir. [A/D]
- Se uma página estiver pesada, ele checaria se o servidor comprime as respostas e se as imagens estão no formato certo. [D]
- Se o PM perguntar "por que o vídeo editado ficou ruim?", ele investigaria recompressão lossy repetida e material gravado em codec de consumo. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** toda a parte conceitual; JPEG x PNG x formatos de edição; nunca descartar originais.
- **Discordo / atualizo:** WebP e VP9 "sem adoção" não vale mais; para web em 2026, WebP/AVIF para imagens e AV1/VP9/H.265 para vídeo são escolhas normais. Ganho: páginas mais leves. Perda: algumas ferramentas antigas não abrem. [C]
- **Complemento:** para o PM, não reinvente: serviços de imagem (Cloudinary, imgproxy, CDN com otimização) convertem e redimensionam automaticamente. [C]

## Correções
| No original | Correto |
|---|---|
| Full HD = "1920 na vertical e 1080 na horizontal" | 1920 na horizontal (largura) × 1080 na vertical (altura); idem 3840 × 2160 |
| 4:2:0 economiza "uns 40%" (48 → 30 bytes) | 4:2:0 usa metade dos dados de 4:4:4 (12 x 24 bits por pixel); 4:2:2 economiza 1/3 |
| CD: 16 bits × 44,1 kHz = 86 KB/s; 2 h cabem em 604 MB | Estéreo: 44.100 × 16 × 2 = 176,4 KB/s; um CD de 650-700 MB cabe 74-80 minutos, não 2 horas |
| FFT tem complexidade "logarítmica" | O(N log N), loglinear |
| Ondas de baixa frequência "começam nos raios gama" | Invertido: raios gama têm a maior frequência; ondas de rádio, a menor |
| "Alta frequência" da DCT = cores que não enxergamos | É frequência espacial (detalhes finos que variam rápido no espaço), não frequência da luz |
| Huffman: 60 bits = 12 bytes | 60 bits = 7,5 bytes |
| LZW = Lempel-Ziv-"Weich", Terry "Weich" | Lempel-Ziv-Welch, Terry Welch |
| Interframe = quadro completo (keyframe); intraframe = delta | Invertido: quadro completo é intra (I-frame); deltas são inter (P/B-frames) |
| YouTube/Netflix 4K em H.264 a 35-45 Mbit/s | Em 2026 usam sobretudo VP9/AV1/HEVC com ~15-25 Mbit/s em 4K (conferir); Blu-ray UHD usa HEVC |
| RAW comprime com Deflate | Depende do fabricante (vários usam JPEG sem perdas ou formatos próprios) |

## Termos explicados para o PM
- **Compressão lossless / lossy:** sem perda (volta igual) / com perda (joga fora o imperceptível).
- **RGB / YUV:** dois jeitos de descrever cor: mistura de vermelho-verde-azul / brilho + duas diferenças de cor.
- **Chroma subsampling (4:2:0):** guardar menos informação de cor que de brilho.
- **DCT / quantização:** transformar blocos de imagem em "ondas" e arredondar as menos importantes.
- **Huffman / LZ77:** códigos curtos para o que é frequente / ponteiros para trechos repetidos.
- **Codec:** o algoritmo que comprime e descomprime áudio/vídeo.
- **Keyframe / delta:** quadro completo / só o que mudou desde o anterior.
- **Bitrate:** quantos bits por segundo o vídeo/áudio precisa.

## Ligações
- Akitando #70 (Git usa zlib/deflate; analogia de deltas): https://akitaonrails.com/2020/02/05/akitando-70-entendendo-git-nao-e-um-tutorial/
- Akitando #95 (árvores, base do Huffman): https://akitaonrails.com/2021/04/06/akitando-95-arvores-o-comeco-de-tudo/
- Akitando #101 (armazenamento, NAS para vídeo): https://akitaonrails.com/2021/07/06/akitando-101-tudo-que-voce-queria-saber-sobre-dispositivos-de-armazenamento/
- Akitando #102 (tiles e paletas do NES): https://akitaonrails.com/2021/07/20/akitando-102-entendendo-sistemas-de-arquivos-fat/
