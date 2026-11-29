# Servindo IA na Nuvem: Meu TTS pessoal | Bastidores do The M.Akita Chronicles

- **Fonte:** https://akitaonrails.com/2026/02/18/servindo-ia-na-nuvem-meu-tts-pessoal-bastidores-do-the-m-akita-chronicles/
- **Data:** 18/02/2026 · **Tipo:** tutorial técnico (série, parte 3)
- **Situação em 2026:** Atual · lições de IA em produção (cold start, volumes, timeouts, pós-processamento, prompts em duas passadas) são duráveis.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Pôr um modelo (Qwen3-TTS) em produção numa GPU serverless exige tratar cold start com health check, pesos num volume de rede, parâmetros de sampling por modo, entrada de qualidade, timeouts em todas as camadas, pós-processamento sério e, acima de tudo, um bom roteiro: o LLM gera em duas passadas e precisa ser proibido de suavizar as opiniões do autor.

## Quando a LLM deve consultar este cartão
- Servir qualquer modelo de IA em produção com custo controlado.
- Gerar áudio/podcast a partir de texto.
- Escrever prompts que transformam conteúdo autoral sem perder a voz do autor.

## Regras práticas
1. Projete esperando cold start (30-90 s): endpoint `/health` que responde 503 enquanto carrega e cliente que faz polling antes de mandar o trabalho. [A]
2. Guarde pesos do modelo em volume de rede persistente, não dentro da imagem Docker nem baixando a cada boot; detecte o volume e tenha fallback. [A]
3. Parâmetros de sampling variam por modo do mesmo modelo (voz fine-tuned: temperatura 0,5; clone: 0,9; valores errados geraram ruído branco). Teste cada modo. [A]
4. Qualidade da entrada domina a saída: áudio de referência sem 300 ms de silêncio no início fez toda geração cortar a primeira sílaba; corrija a entrada, não a saída. [A]
5. Timeouts em todas as camadas: limite de tokens gerados, timeout do processo, timeout HTTP; GPU cobra por segundo. [A]
6. Pós-processamento é metade do trabalho: normalização de loudness em duas passadas (-14 LUFS para Spotify), re-encode para formato único antes de concatenar, MP3 com metadados. [A]
7. Separe o servidor de ML (Python) da aplicação (Ruby) com interface HTTP. [A]
8. Para transformar conteúdo complexo, use duas passadas de LLM: estruturar (rascunho) e depois naturalizar (refino). [A]
9. Descreva personalidade com regras e exemplos concretos de fala, não adjetivos ("declarativo, nunca 'talvez'"). [A]
10. Normalize para fala: expanda siglas no prompt das duas passadas (o LLM reintroduz siglas). [A]
11. Instrua explicitamente: "mude o COMO, nunca o QUÊ"; preserve opiniões originais. O LLM tende a homogeneizar e "equilibrar" opiniões fortes. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Qualidade similar à ElevenLabs por fração do custo, e aprendizado | ~US$ 0,50-1,50 por episódio | 2026 | Sim, com custo alto de descoberta |
| Polling simples é melhor que "warm pool" 10x mais caro | — | 2026 | Para volume baixo, sim |
| IA sem orquestração confiável é "só um script caro que trava" | — | 2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Qwen3-TTS | TTS com clonagem e fine-tuning | Voz própria | — | GPU ≥ 6 GB | Atual |
| RunPod serverless + Network Volume | GPU por segundo | Uso esporádico | Carga contínua | Nuvem | Atual |
| FastAPI/Python | Servidor de inferência | — | — | Docker | Atual |
| ffmpeg `loudnorm` | Normalizar áudio | Podcast | — | — | Atual |

## Receitas e comandos
```bash
ffmpeg -i in.wav -af loudnorm=I=-14:print_format=json -f null -          # passo 1: medir
ffmpeg -i in.wav -af loudnorm=I=-14:measured_I=...:measured_TP=... out.wav # passo 2: aplicar
```

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para a IA reescrever um texto dele (resumo, roteiro, tradução), ele instruiria explicitamente a preservar opiniões e só mudar a forma. [A]
- Se um serviço de IA for chamado raramente, ele usaria GPU serverless com health check. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** todas as lições; a regra 11 vale para qualquer tarefa de reescrita pedida pelo PM.
- **Ressalva [C]:** clonagem de voz só com a própria voz ou com consentimento.

## Termos explicados para o PM
- **Cold start:** demora na primeira chamada enquanto o modelo é carregado.
- **LUFS:** medida de volume percebido; plataformas exigem um alvo.
- **Health check:** endereço que diz se o serviço está pronto.

## Ligações
- Vibe Code: Do Zero à Produção em 6 Dias · https://akitaonrails.com/2026/02/16/vibe-code-do-zero-a-producao-em-6-dias-the-m-akita-chronicles/
- Jobs Assíncronos que sobrevivem ao Caos · https://akitaonrails.com/2026/02/19/jobs-asssincronos-que-sobrevivem-ao-caos-bastidores-do-the-m-akita-chronicles/
