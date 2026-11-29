# Boas práticas de projetos de código aberto com LLM - O Mínimo

- **Fonte:** https://akitaonrails.com/2026/05/30/boas-praticas-projetos-codigo-aberto-llm-o-minimo/
- **Data:** 30/05/2026 · **Tipo:** post (ensaio + tutorial)
- **Situação em 2026:** Atual · reflete o fluxo dele em 2026 com Claude Code e Codex; é a versão mais recente das ideias de testes, CI e deploy simples que ele defende desde 2022.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Gerar código com LLM é a parte fácil; um projeto só está pronto para publicar com (1) instalação de um comando, (2) testes e CI que dão confiança, (3) documentação que começa pelo problema resolvido; e padronizar releases (por tag) e deploys (`bin/deploy`) é o que permite pedir ao agente "solta a release" ou "faz o deploy" com segurança.

## Quando a LLM deve consultar este cartão
- Preparar um projeto do PM para outras pessoas usarem (open source ou interno).
- Configurar CI (GitHub Actions), releases e changelog.
- Empacotar um binário para várias plataformas.
- Fazer deploy simples num servidor próprio.
- Escrever o README.
- Revisar pull requests com ajuda de LLM.

## Regras práticas
1. Ordem de prioridade antes de publicar: instalação fácil > testes e CI > documentação. Sem os três, é "um arquivo morto público". [A]
2. Ofereça vários caminhos de instalação (Homebrew, AUR `-bin`, `cargo install`, mise, tarball direto); não exija que o usuário compile. [A]
3. Compile uma vez por arquitetura e reempacote o mesmo binário em todos os formatos (Docker, AUR, Homebrew, RPM/DEB via nfpm, AppImage); publique o `sha256`. [A]
4. macOS exige assinatura e notarização (conta Apple Developer paga); no Windows, se não assinar, avise do SmartScreen no README. [A]
5. CI em todo push/PR com formatação, linter, testes e auditoria de segurança (Rust: `cargo fmt --check`, `clippy -D warnings`, `test`, `audit`; Rails: rubocop, brakeman, bundler-audit, Minitest). [A]
6. Use LLM para revisar PR com instrução explícita de não confiar na descrição do autor, auditar regressões, qualidade e cobertura; depois de muitas mudanças, peça auditoria de código morto, duplicação, números mágicos, testes e documentação. Quem decide é o humano. [A]
7. Release separada do CI, disparada por tag `v*.*.*` (`git tag v0.5.0 && git push origin v0.5.0`). [A]
8. Em cross-compilation, rode testes só nos alvos nativos; use cache de build (`Swatinem/rust-cache`). [A]
9. Mantenha `CHANGELOG.md` (Keep a Changelog) e extraia a seção da versão automaticamente para as notas da release, junto com instruções de instalação e checksums. [A]
10. Torne passos de publicação idempotentes (ex.: ignorar "already exists" no `cargo publish`). [A]
11. Deploy simples para quem trabalha sozinho: `bin/deploy` = build da imagem → push para registry → SSH no servidor com `docker compose pull/down/up -d`. Sem Kubernetes nem Kamal se o problema não exige. [A]
12. Segredos de deploy em arquivo ignorado pelo Git (`config/deploy.env`); versione só o `.example`. [A]
13. Dockerfile multi-estágio, imagem final enxuta, usuário não-root; compose de produção com `image:`, volumes persistentes e `restart: always`. [A]
14. README começa pelo problema que resolve e para quem; detalhes de stack vão para `docs/`. "Ninguém liga pra sua stack." [A]
15. Antes de codar, responda em uma frase "que problema isso resolve, e para quem?"; senão é solução procurando problema. [A]
16. Padronize a estrutura entre projetos: o agente de IA não precisa adivinhar e a automação fica confiável. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Instalação fácil é o pilar mais importante | Atrito perde 90% dos curiosos | 2026 | Sim |
| Opus e GPT revisam código melhor que ele em consistência | Não cansam | 2026 | Sim, com humano decidindo |
| Kubernetes/Kamal são desnecessários para dev solo com home server | Problema que ele não tem | 2026 | Sim; coerente com "não faça o que não precisa hoje" (#113) |
| UX/superfície do usuário vale mais que engenharia interna | Projeto genial que ninguém roda não vai longe | 2026 | Sim |
| Não assina binários Windows em projeto pessoal | Certificado caro | 2026 | Troca aceitável [D] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Code, Codex | Agentes de programação | Gerar código, releases, deploys, revisão | No piloto automático | — | Atual |
| GitHub Actions | CI e release | Sempre | — | — | Atual |
| Homebrew tap, AUR, mise, crates.io | Distribuição | CLIs | — | macOS/Linux | Atual |
| nfpm, appimagetool, `lipo`, `codesign`/`notarytool` | Empacotamento e assinatura | Binários multiplataforma | — | — | Atual |
| cross | Cross-compilation Rust | ARM a partir de x86 | Rodar testes desses alvos | Linux | Atual |
| Keep a Changelog | Formato de changelog | Sempre | — | — | Atual |
| Gitea (registry Docker), openSUSE MicroOS | Infra do home server dele | Homelab | — | Linux | Atual |
| Rust, Ruby on Rails, Flutter, Tauri | Stacks dos projetos dele | — | — | — | Atual |

## Receitas e comandos
```sh
#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../config/deploy.env"   # fora do Git
IMAGE="${REGISTRY_HOST}:${REGISTRY_PORT}/usuario/app:latest"
docker build -t "$IMAGE" .
docker push "$IMAGE"
ssh "${DEPLOY_USER}@${DEPLOY_HOST}" "cd ${REMOTE_DIR} && docker compose pull && docker compose down --remove-orphans && docker compose up -d"
```
```yaml
on:
  push:
    tags: ['v*.*.*']
  workflow_dispatch:
```
- Extrair a seção do changelog: script `awk` que imprime de `## [versão]` até o próximo `## [`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM disser "o app está pronto", ele perguntaria: um estranho instala com um comando? Há CI? O README diz que problema resolve? [A]
- Se o PM quiser publicar, ele criaria release por tag com changelog e checksums. [A]
- Se o PM pedir deploy, ele faria um `bin/deploy` simples com Docker Compose antes de qualquer orquestrador. [A]
- Se chegar um PR, ele mandaria a LLM auditar o código real, não a descrição, e decidiria pessoalmente. [A]
- Se o PM começar pelo nome da tecnologia, ele puxaria a conversa para o problema e o usuário. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** os três pilares, padronização para automação por agentes, release por tag, segredos fora do Git, README pelo problema.
- **Concordo em parte:** deploy com `:latest` e `down`/`up` causa alguns segundos fora do ar e dificulta rollback; aceitável num home server, mas para algo com usuários reais, use tags de versão na imagem e um passo de rollback. (Ele próprio, no #149, recomenda fixar versões.) [C]
- **Discordo / alternativa:** nada de fundo. Para qualquer projeto pequeno do PM, aplicar já: CI com testes, README pelo problema, `bin/deploy` documentado.

## Termos explicados para o PM
- **CI:** robô que testa cada mudança automaticamente.
- **Release por tag:** marcar uma versão (v1.2.3) no Git e deixar o robô empacotar e publicar.
- **Changelog:** lista do que mudou em cada versão.
- **Checksum (sha256):** impressão digital do arquivo para conferir que não foi adulterado.
- **Registry Docker:** depósito de imagens de containers.
- **Notarização:** verificação da Apple que libera o app para abrir no macOS.

## Ligações
- [Akitando] #113 - Os 12 Fatores (testes, CI, deploy contínuo): https://akitaonrails.com/2022/01/29/akitando-113-a-forma-ideal-de-projetos-web-os-12-fatores/
- [Akitando] #130 - Rant: Projetos, TESTES e Estimativa: https://akitaonrails.com/2022/10/25/akitando-130-rant-projetos-testes-e-estimativa-rated-r/
- [Akitando] #149 - Docker Compose e testes de carga: https://akitaonrails.com/2023/12/16/akitando-149-configurando-docker-compose-postgres-com-testes-de-carga-parte-final-da-rinha-de-backend/
