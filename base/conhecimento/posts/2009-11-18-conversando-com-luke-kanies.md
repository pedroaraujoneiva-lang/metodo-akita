# Conversando com Luke Kanies

- **Fonte:** https://akitaonrails.com/2009/11/18/conversando-com-luke-kanies/
- **Data:** 18/11/2009 · **Tipo:** entrevista (Akita entrevista o criador do Puppet)
- **Situação em 2026:** Datado · os princípios de gerência de configuração continuam (não alterar servidor à mão, conseguir recriar qualquer máquina rápido); o Puppet perdeu espaço para Ansible, Terraform, imagens e containers.
- **Marcação:** [A] o Akita diz · [L] Kanies diz (resumido) · [D] deduzido · [C] complemento seu

## Em uma frase
Com mais de uma dúzia de servidores, configuração manual vira pesadelo; descreva a infraestrutura em código, de forma que nenhuma máquina precise ser alterada à mão e qualquer uma possa ser recriada rapidamente.

## Quando a LLM deve consultar este cartão
- O PM pergunta como manter vários servidores configurados igual.
- Escolher ferramenta de automação de infraestrutura (Puppet, Chef, Ansible).
- Discutir aproximação entre dev e ops (quem cuida de logs, backup da aplicação).
- Avaliar conformidade (ITIL, CoBIT) vs. prática real.

## Regras práticas
1. Duas regras de gerência de configuração: nunca entrar numa máquina para mudar sua configuração; conseguir reimplantar qualquer máquina rapidamente. [L]
2. Infraestrutura precisa de automação confiável assim como código precisa de testes e integração contínua. [A]
3. Prefira ferramentas com camada de abstração de recursos (falar em "usuário", "pacote", "serviço", não em rpm/adduser) e dependências explícitas (reiniciar serviço quando a config muda). [L]
4. Faça o desenvolvedor entregar junto a automação de operação da sua aplicação (rotação de logs, backup): se falta, é bug dele. Isso aproxima dev e ops. [L]
5. Escalar operações adicionando gente ("meatcloud") não funciona; escale ferramentas e práticas. [L]
6. Servidor de desenvolvimento embutido (Webrick) é só para prova de conceito; em produção use servidor de aplicação próprio. [L]
7. Normas como ITIL servem para regulação e checklist; não resolvem problemas operacionais por si. [L, endossado na pergunta do Akita [A]]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| A maioria das empresas pequenas e médias ainda configura servidores à mão ou com scripts soltos | Observação | 2009 | Ainda comum em 2026, mas menos [C] |
| ITIL/CoBIT não parecem funcionar em web dinâmica | Ambientes que mudam rápido | 2009 | Opinião razoável |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Puppet | Gerência de configuração declarativa (cliente/servidor ou standalone) | Frotas grandes de servidores longevos | Infra baseada em containers/imagens imutáveis [C] | Linux/Unix | Vivo, mas em declínio relativo [C] |
| CFEngine | Pioneiro de gerência de configuração (C, leve) | Escala horizontal extrema | — | Unix | Nicho [C] |
| Facter | Coletar fatos do host para o Puppet | — | — | Linux | Atual com Puppet |
| Webrick / Mongrel / Passenger | Servidores de app Ruby | Webrick só para teste | Webrick em produção | Linux | Mongrel morto; Passenger vive; Puma é o padrão [C] |
| ITIL, CoBIT | Normas de governança de TI | Regulação | Como solução técnica | — | Ainda existem |

## Como o Akita decidiria (heurísticas)
- Se o PM tiver mais de um punhado de servidores configurados à mão, ele recomendaria automatizar com ferramenta de configuração. [D]
- Se o PM perguntar se precisa de ITIL, ele priorizaria automação e boas práticas antes de certificação. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** as duas regras de ouro e "dev entrega a operação da app".
- **Concordo em parte:** Puppet: para projeto pequeno em 2026, Docker/Compose, PaaS ou Ansible são mais simples; para provisionar nuvem, Terraform/OpenTofu. [C]

## Termos explicados para o PM
- **Gerência de configuração:** descrever em código como cada servidor deve estar, e a ferramenta faz ficar assim.
- **Meatcloud:** piada para "nuvem de gente": resolver escala contratando mais pessoas.
- **Dev/Ops:** desenvolvimento e operações (quem mantém servidores).

## Ligações
- Conversando com Adam Jacob · https://akitaonrails.com/2009/11/18/conversando-com-adam-jacob/
- [Akitando] #47 - Entendendo "Devops" para Iniciantes (Parte 1) · https://akitaonrails.com/2019/04/10/akitando-47-entendendo-devops-para-iniciantes-em-programacao-parte-1-serie-comecando-aos-40/
