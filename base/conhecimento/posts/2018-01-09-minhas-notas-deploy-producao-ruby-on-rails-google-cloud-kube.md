# Minhas Notas sobre Deploy Produção do Ruby on Rails no Google Cloud Kubernetes Engine

- **Fonte:** https://akitaonrails.com/2018/01/09/minhas-notas-deploy-producao-ruby-on-rails-google-cloud-kubernetes/
- **Data:** 09/01/2018 · **Tipo:** notas técnicas (não é passo a passo)
- **Situação em 2026:** Datado nos detalhes (APIs `extensions/v1beta1` e `apps/v1beta1` removidas, Container Builder virou Cloud Build, Container Registry virou Artifact Registry, ingress-nginx oficial, cert-manager); os **requisitos de produção** listados e os alertas sobre complexidade continuam valendo.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Kubernetes no Google Cloud dá escala, rolling updates sem downtime, banco gerenciado e segredos fora do código, mas só deve ser usado em produção por quem já tem experiência em infraestrutura Linux, define requisitos antes de escrever YAML e não copia tutoriais às cegas; para os demais, Heroku continua a aposta mais segura.

## Quando a LLM deve consultar este cartão
- **PM pergunta se deve usar Kubernetes.**
- Definir requisitos de infraestrutura de produção.
- Containerizar um app Rails (Dockerfile, segredos, migrações).

## Regras práticas
1. Sem experiência em servidores Linux e infraestrutura, não use Kubernetes em produção; use PaaS. [A]
2. Defina requisitos antes do primeiro YAML: escala horizontal, rolling update, disco persistente com snapshot, banco gerenciado com backup e réplica, gestão de segredos, imagens Docker, IP fixo, terminação SSL, CDN e proteção DDoS, segurança fechada por padrão, alta disponibilidade. [A]
3. O app precisa ser 12-factor e shared-nothing: nada em disco local, sessão fora da memória, assets com fingerprint. [A]
4. Instrumente (New Relic, Rollbar) e passe análise de segurança no CI (Brakeman). [A]
5. Segredos em variáveis de ambiente / Secrets do cluster, nunca no código. [A]
6. Use banco gerenciado (Cloud SQL ≈ RDS), não banco em container próprio; idem Redis. [A]
7. Em infraestrutura, prefira a versão estável à mais nova (o proxy 1.11 trouxe problemas; voltou à 1.09). [A]
8. Nunca use templates automatizados de infraestrutura sem saber o que fazem; faça à mão primeiro. [A]
9. Mostre no prompt do terminal em qual cluster você está, para não fazer deploy de staging em produção. [A]
10. Separe pools de máquinas por tipo de carga (web, workers pesados, load balancer) com labels. [A]
11. Migrações que quebram compatibilidade exigem janela de manutenção mesmo com rolling update. [A]
12. A inicialização usada em `assets:precompile` não pode depender do banco (o build da imagem não tem banco). [A]
13. Meça o TTFB (alvo ≤ 1 s) com e sem CDN para achar gargalos. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Google Cloud é bom contrapeso à AWS | Testou dois meses | 2018 | Sim [C] |
| CDN é obrigatória, mas não suficiente: precisa de proteção DDoS (Cloudflare) | 2018 | — | Sim |
| Prefere variáveis de ambiente (figaro) aos secrets do Rails | Compatível com Heroku/K8s | 2018 | Hoje `credentials` melhorou, mas ENV segue padrão em containers [C] |
| Rails ainda tem o melhor pipeline de assets com fingerprint | — | 2018 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Kubernetes (GKE) | Orquestrar containers | Times com infra madura, muitos serviços | App único, time pequeno sem infra | Linux (containers) | Ativo; GKE Autopilot simplifica [C] |
| Docker | Imagens | Sempre que containerizar | — | Linux | Ativo |
| Cloud SQL + Cloud SQL Proxy | PostgreSQL gerenciado | Produção | — | GCP | Ativos |
| NGINX Ingress Controller | Entrada HTTP + SSL | K8s | — | K8s | ingress-nginx; Gateway API emergindo [C] |
| Cloudflare | CDN + DDoS | Sempre | — | — | Ativo |
| Passenger | Servidor app no container | — | — | — | Ativo; Puma mais comum [C] |
| New Relic, Rollbar, Brakeman Pro | Observabilidade e segurança | Sempre | — | — | Brakeman gratuito é suficiente [C] |
| figaro | ENV | — | — | — | Pouco usado; dotenv/credentials [C] |
| Kamal (Rails 8) | Deploy de containers em VPS sem K8s | App Rails único | — | Linux | Alternativa atual mais simples [C] |

## Receitas e comandos
```bash
gcloud container clusters get-credentials my-web-production   # confira SEMPRE o cluster
kubectl create secret generic my-env --from-literal=SECRET_KEY_BASE=...
kubectl set image deployment web my-app=REGISTRY/my-app:TAG --record
kubectl rollout status deployment web                          # [C]
kubectl exec -it POD -- bin/rails db:migrate
```

## Como o Akita decidiria (heurísticas)
- Time pequeno, um app Rails: PaaS (ou, em 2026, Kamal num VPS). [A/C]
- Empresa com equipe de infraestrutura e vários serviços: Kubernetes gerenciado, com requisitos escritos antes. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a lista de requisitos e o alerta de complexidade.
- **Concordo em parte:** o exemplo coloca `SECRET_KEY_BASE xpto` no Dockerfile e senha `abcd1234`; são placeholders, mas a LLM nunca deve reproduzir segredos em imagens. [C]
- **Discordo / alternativa:** para a maioria dos apps Rails em 2026, Kubernetes é excesso; Kamal ou PaaS resolvem com fração do esforço. [C]

## Correções
| No original | Correto |
|---|---|
| `apiVersion: extensions/v1beta1` / `apps/v1beta1` / `batch/v1beta1` | Hoje `apps/v1`, `networking.k8s.io/v1`, `batch/v1` [C] |
| "LB_INGRESS_IP" no texto × `LB_ADDRESS_IP` no comando | mesma variável com nomes trocados [C] |
| Comando `kubectl create secret generic tls-dhparam` repetido | duplicado [C] |
| `deploy/web-svc.yaml` × `web-svc.yml` | extensões inconsistentes [C] |

## Termos explicados para o PM
- **Kubernetes:** sistema que decide em quais máquinas rodar seus containers, reinicia os que caem e distribui tráfego.
- **Pod:** a menor unidade do Kubernetes (um ou mais containers juntos).
- **Rolling update:** troca gradual de versões, uma instância por vez, sem tirar o site do ar.
- **Ingress:** porta de entrada HTTP do cluster.
- **TTFB:** tempo até o primeiro byte da resposta chegar.

## Ligações
- "Sua aplicação Rails está pronta para Produção?" (2016), "Ruby, a linguagem do mundo Cloud" (2013), mesmo lote.
