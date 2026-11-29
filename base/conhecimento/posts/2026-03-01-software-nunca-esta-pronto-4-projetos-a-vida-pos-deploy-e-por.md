# Software Nunca Está 'Pronto' — 4 Projetos, a Vida Pós-Deploy, e Por Que One-Shot Prompt É Mito

- **Fonte:** https://akitaonrails.com/2026/03/01/software-nunca-esta-pronto-4-projetos-a-vida-pos-deploy-e-por-que-one-shot-prompt-e-mito/
- **Data:** 01/03/2026 · **Tipo:** ensaio + relato (pós-produção de 4 projetos)
- **Situação em 2026:** Atual · a tese "software pronto é software morto" e a disciplina pós-deploy não envelheceram.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
125 commits depois do "pronto" em 4 projetos provam que os problemas reais só aparecem em produção; one-shot serve para demo, produção exige iteração com TDD, CI, small releases e decisões humanas com contexto operacional.

## Quando a LLM deve consultar este cartão
- O PM acha que o projeto "acabou" depois do deploy.
- Planejar o trabalho pós-lançamento (bugs, features que surgem do uso, operação).
- Tornar o modelo de LLM trocável num app que usa IA.
- Lidar com APIs externas que limitam requisições (429).
- Aceitar contribuições externas num projeto open source.
- Prompts de persona que ficam "mornos".

## Regras práticas
1. Depois do primeiro deploy, planeje continuar: features surgem do uso real (seção Steam, preview, detecção de rostos) e bugs só aparecem com dados reais. [A]
2. Toda feature nova vem com teste; todo bug corrigido vem com teste de regressão. [A]
3. Crie ferramentas de pré-visualização para conteúdo gerado por IA antes de publicar, e isole falhas por seção para uma seção quebrada não derrubar as outras. [A]
4. Centralize o nome do modelo de LLM numa única configuração; trocar de modelo deve ser 1 linha (ele teve que mexer em 24 arquivos para trocar Claude por Grok-4). [A]
5. Para API que responde 429/timeout num job agendado, considere circuit breaker (parar de chamar por N segundos e devolver vazio) em vez de retry com backoff, quando resultado vazio é melhor que atraso em cascata. O agente implementa se pedirem, mas não sugere: depende de contexto operacional. [A]
6. Persona de LLM "suaviza" com o tempo; corrija com micro-ajustes de prompt após ler a saída real (banir aberturas repetidas, padrões formulaicos, forçar substância), e/ou dê ao operador "moods" explícitos. [A]
7. Emails acima de ~102 KB são cortados pelo Gmail; cheque o tamanho antes de enviar. [A]
8. Ao parsear dados de APIs localizadas (ex.: Steam com `l=brazilian`), espere abreviações de mês no idioma local. [A]
9. Não comite conteúdo gerado; verifique o `.gitignore`. [A — ele teve que remover 1.504 linhas comitadas por acidente]
10. Ao aceitar PR externo, faça merge e em seguida endureça (testes, correções) no commit seguinte; o maintainer é responsável pela qualidade final. [A]
11. Comunidade só contribui com projeto que tem CI verde, documentação e releases versionadas. [A]
12. Antes de implementar uma feature com escolha de modelo/algoritmo (ex.: detecção de rostos), faça benchmark A/B; ciclo: benchmark → implementar → refatorar. [A]
13. Releases pequenas e frequentes (7 releases em 7 dias); deu problema, volta uma versão. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Software "pronto" não existe | 125 commits pós-publicação em 10 dias | mar/2026 | Sim |
| One-shot é para demo; iteração é para produção | Nenhum bug pós-deploy era previsível | mar/2026 | Sim |
| Pós-produção não é "manutenção", é desenvolvimento | Features, refatoração, segurança | mar/2026 | Sim |
| Sênior que recusa IA está deixando 90% do ganho na mesa | 692 commits, 4.057 testes em 1 mês | mar/2026 | Sim, na visão dele |
| Usar IA só como autocomplete é desperdício | Ganho vem do pair programming em tempo integral | mar/2026 | Sim |
| Trocou Claude por Grok-4 na geração de comentários | Modelo anterior fraco num domínio específico | mar/2026 | Escolha pontual de modelo; reavaliar sempre [D] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Grok-4 (x-ai, via OpenRouter) | Gerar comentários da persona | Quando o benchmark do domínio favorece | — | API | Conferir modelo atual |
| Brave Search API | Busca web | Bot | Sem tratar 429 | API | Atual |
| ONNX Runtime, SCRFD + ArcFace | Detecção e reconhecimento de rostos nativo em Rust | Desktop sem Python | — | Multiplataforma | Atual |
| dHash + SHA-256 | Duplicatas (perceptual + exata) | Catálogo de imagens | — | — | Atual |
| AUR + GitHub Actions | Publicação automática no Arch Linux | Apps Linux | — | Arch | Atual |
| Code signing / notarização macOS | Distribuir DMG | Apps macOS | — | macOS | Atual |

## Receitas e comandos
```ruby
# circuit breaker simples
CIRCUIT_BREAKER_SECONDS = 120
return [] if circuit_open?
response = brave_search(query, max_results)
if response.code == 429
  trip_circuit!   # para de chamar por 120 s
  return []
end
```

## Como o Akita decidiria (heurísticas)
- Se o PM disser "lançamos, acabou", ele planejaria a fase pós-produção como desenvolvimento normal, com testes para cada correção. [A]
- Se uma API externa começar a limitar, ele perguntaria primeiro o contexto operacional (horário, volume) antes de escolher retry ou circuit breaker. [A]
- Se o projeto usar LLM, deixaria o modelo numa config única desde o início. [A/D]
- Se um contribuidor mandar PR, ele mergearia e endureceria logo depois. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a tese central; é a principal correção ao marketing de "app pronto em 10 minutos".
- **Concordo em parte:** as estimativas de "sênior sem IA levaria 3–4 semanas" são palpites dele; úteis como ordem de grandeza. [D]
- **Discordo / alternativa:** circuit breaker vs retry é escolha de contexto; para chamadas de usuário interativo, retry curto com backoff costuma ser melhor. A LLM deve perguntar ao PM o que é pior: atraso ou resultado vazio. [C]

## Termos explicados para o PM
- **Pós-produção:** tudo que acontece depois que o sistema está no ar.
- **429:** código HTTP de "muitas requisições, espere".
- **Circuit breaker:** "disjuntor": depois de erros, para de chamar o serviço por um tempo.
- **Backoff exponencial:** esperar cada vez mais entre tentativas.
- **Maintainer:** quem cuida e aprova mudanças num projeto open source.

## Ligações
- Do Zero à Pós-Produção em 1 Semana (20/02/2026): https://akitaonrails.com/2026/02/20/do-zero-a-pos-producao-em-1-semana-como-usar-ia-em-projetos-de-verdade-bastidores-do-the-m-akita-chronicles/
- Vibe Code: clone do Mega (21/02/2026): https://akitaonrails.com/2026/02/21/vibe-code-fiz-um-clone-do-mega-em-rails-em-1-dia-pro-meu-home-server/
- Frank Sherlock (23/02/2026): https://akitaonrails.com/2026/02/23/vibe-code-fiz-um-indexador-inteligente-de-imagens-com-ia-em-2-dias/
- FrankMD parte 1 (01/02/2026, fora do lote): https://akitaonrails.com/2026/02/01/vibe-code-fiz-um-editor-de-markdown-do-zero-com-claude-code-frankmd-part-1/
