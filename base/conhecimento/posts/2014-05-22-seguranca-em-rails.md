# Segurança em Rails

- **Fonte:** https://akitaonrails.com/2014/05/22/seguranca-em-rails/
- **Data:** 22/05/2014 · **Tipo:** tutorial / lista de ferramentas
- **Situação em 2026:** Atual · guia oficial de segurança, Brakeman, bundler-audit e Rack::Attack continuam válidos; hoje também Dependabot/GitHub alerts. OSVDB foi encerrado (2016); os avisos usam CVE/GHSA.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Ninguém pode dizer "minha aplicação é segura", só "sem vulnerabilidades conhecidas": acompanhe os avisos, rode scanners de código e de dependências, e proteja contra força bruta e robôs abusivos.

## Quando a LLM deve consultar este cartão
- Preparar app Rails (ou outro) para produção.
- Rotina de manutenção de dependências.
- Ataques de força bruta ou scraping excessivo.

## Regras práticas
1. Leia o guia oficial de segurança do framework; muitas proteções vêm ligadas por padrão e podem ser desligadas por descuido. [A]
2. Acompanhe a lista oficial de avisos de segurança do framework. [A]
3. Rode Brakeman periodicamente (no CI) para achar SQL injection, XSS etc. no seu código. [A]
4. Rode bundler-audit (atualizando a base com `bundle-audit update`) para achar gems com vulnerabilidades no `Gemfile.lock`; atualize e rode de novo. [A]
5. Dependências puxadas direto de repositório Git não são verificadas pelo audit; evite ou acompanhe manualmente. [A]
6. Use Rack::Attack (ou o servidor/balanceador) para limitar taxa, bloquear força bruta e listas de IP, especialmente em PaaS sem acesso ao servidor web. [A]
7. Proteja SSH do servidor com fail2ban. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Só é "segura" uma aplicação offline num bunker | Tudo é quebrável | 2014 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Brakeman | Análise estática de segurança Rails | Sempre (CI) | — | Ruby | Atual (Rails 7.2+ já inclui no app novo) [C] |
| bundler-audit / Ruby Advisory DB | Vulnerabilidades em gems | Sempre (CI) | — | Ruby | Atual |
| Rack::Attack | Limitar taxa, bloquear IPs | Apps expostos | — | Rack | Atual (Rails 8 tem `rate_limit` nativo) [C] |
| fail2ban | Bloquear força bruta no servidor | VPS/servidor próprio | — | Linux | Atual |
| Dependabot / GitHub security alerts | Avisos automáticos | Sempre [C] | — | GitHub | Atual |

## Receitas e comandos
```bash
gem install bundler-audit      # original: "bundler-install" (erro)
bundle-audit update && bundle-audit check
bundle update nokogiri mini_magick rails
brakeman
```

## Como o Akita decidiria (heurísticas)
- Antes de qualquer deploy, a LLM roda Brakeman e bundler-audit e relata o resultado ao PM como "sem vulnerabilidades conhecidas", nunca "seguro". [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** integralmente.

## Correções
| No original | Correto |
|---|---|
| `gem install bundler-install` | `gem install bundler-audit` |
| "Vale a pensa" | Vale a pena |

## Termos explicados para o PM
- **Vulnerabilidade conhecida:** falha já publicada, com correção disponível.
- **Força bruta:** tentar milhares de senhas até acertar.
- **Rate limit:** limitar quantos pedidos alguém pode fazer por minuto.
- **Scraper:** robô que copia conteúdo do site.

## Ligações
- Quais são algumas das piores práticas para aplicações Ruby on Rails? — https://akitaonrails.com/2013/03/24/quais-sao-algumas-das-piores-praticas-para-aplicacoes-ruby-on-rails--2/
- [Small Bite] Session Injection Challenge — https://akitaonrails.com/2014/08/28/small-bite-session-injection-challenge/
