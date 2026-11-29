# Gerando Imagens com I.A - até estilo Ghibli - com Docker e CUDA

- **Fonte:** https://akitaonrails.com/2025/04/20/gerando-imagens-com-i-a-ate-estilo-ghibli-com-docker-e-cuda/
- **Data:** 20/04/2025 · **Tipo:** tutorial
- **Situação em 2026:** Atual · o desenho do ambiente (Docker Compose, listas de modelos/extensões declarativas, volume de venv, reinstalar só o que mudou) é reaproveitável; versões e modelos mudam rápido.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Para ter controle profissional sobre geração de imagens (em vez do ChatGPT que recusa pedidos aleatoriamente), ele empacotou o ComfyUI em Docker Compose com downloads declarativos de modelos e extensões e atualização incremental de dependências Python.

## Quando a LLM deve consultar este cartão
- Montar ambiente reprodutível para ferramenta com plugins e muitas dependências Python.
- Decidir entre serviço de IA fechado e pipeline local controlável.
- Projetar scripts de inicialização idempotentes (só baixa/instala o que falta ou mudou).

## Regras práticas
1. Para trabalho profissional, prefira pipeline que você controla; serviço fechado que recusa pedidos sem critério claro "não dá pra confiar pra trabalhar". [A]
2. Declare dependências externas (URLs de modelos, repositórios de extensões) em arquivos de configuração versionados (`models.conf`, `extensions.conf`); assim reinstalar a máquina não depende de memória. [A]
3. Faça o script de entrada idempotente: baixar só o que ainda não existe e reinstalar dependências só das extensões cujo commit mudou (guardar o hash do último commit). [A]
4. Separe o que é estático (imagem Docker) do que muda depois (volumes: modelos, extensões, venv). [A]
5. Quando trocar a base (ex.: Ubuntu 22 → 24, Python 3.11 → 3.12) ou atualizar o app, rebuild da imagem e apague o volume do venv para não sobrar dependência incompatível. [A]
6. Rode `docker compose up` sem `-d` em uso local para ver o console; muitos erros de extensões só aparecem ali. [A]
7. Evite base velha demais por medo de quebrar: "acabei usando velha demais e quebrou do mesmo jeito". [A]
8. Extensão quebrada: remova a pasta dela de `custom_nodes` e reinicie. [A]
9. Mantenha os dados grandes (500 GB de modelos) fora do container para backup e portabilidade (levar a pasta e subir em outra máquina, "zero-setup"). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Imagens Ghibli do ChatGPT são "gerador de memes", não ferramenta profissional | Recusas aleatórias, falta de controle | Abr/2025 | Em parte; o ponto de controle vale [D] |
| ComfyUI é a melhor interface de workflows de imagem | Controle de cada etapa (mapa de profundidade, bordas) | 2025 | Ainda referência em 2026 [C] |
| Gerenciar dependências Python é "um pesadelo" | Extensões que quebram outras | 2025 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ComfyUI | Workflows visuais de geração de imagem/vídeo | Controle fino | Quem quer só clicar | Linux/Windows, GPU | Atual |
| ComfyUI-Manager e extensões (ReActor, LivePortrait, UltimateSDUpscale, controlnet_aux) | Novos nós | Conforme workflow | Extensões mal mantidas | — | Atual |
| Docker Compose | Orquestrar container + volumes | Apps com vários volumes | — | Linux | Atual |
| Flux, SDXL, Illustrious, Mistoon | Modelos de imagem | Estilos diferentes | — | GPU | Mudam rápido [C] |
| RunPod | GPU alugada | Sem infra local | — | Nuvem | Atual |

## Receitas e comandos
```bash
git clone https://github.com/akitaonrails/ComfyUI-Docker-CUDA-preloaded.git
cd ComfyUI-Docker-CUDA-preloaded && docker compose build && docker compose up
# limpar venv após trocar base/atualizar
docker compose down && docker volume rm comfyui-venv && rm ./custom_nodes/.last_commits/*.commit
```

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "um ambiente que eu consiga recriar em outra máquina", ele declararia tudo em arquivos de configuração e scripts idempotentes, com dados pesados em volumes. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** declaratividade, idempotência, separar imagem de estado.
- **Concordo em parte:** baixar ~500 GB por padrão é exagero para quem está começando; melhor uma lista mínima e opcionais.
- **Discordo / alternativa:** para Python, gerenciadores mais novos (ex.: `uv`) reduzem o "pesadelo" de dependências [C].

## Termos explicados para o PM
- **Idempotente:** rodar de novo não estraga nada; só faz o que falta.
- **Volume Docker:** pasta que sobrevive quando o container é apagado.
- **Workflow de nós:** programação visual ligando caixinhas, cada uma uma etapa.

## Ligações
- Entendendo o Básico de ComfyUI · https://akitaonrails.com/2025/04/20/entendendo-o-basico-de-comfyui-pra-gerar-imagens-com-i-a/
