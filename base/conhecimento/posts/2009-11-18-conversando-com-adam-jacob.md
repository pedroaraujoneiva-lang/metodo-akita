# Conversando com Adam Jacob

- **Fonte:** https://akitaonrails.com/2009/11/18/conversando-com-adam-jacob/
- **Data:** 18/11/2009 · **Tipo:** entrevista (Akita entrevista Adam Jacob e Jesse Robbins, Opscode/Chef)
- **Situação em 2026:** Datado · conceitos de idempotência, estado desejado e "infraestrutura como código versionada" são atemporais; o Chef em si perdeu relevância para Ansible, Terraform e containers.
- **Marcação:** [A] o Akita diz · [O] Opscode diz (resumido) · [D] deduzido · [C] complemento seu

## Em uma frase
Descreva o estado final desejado de cada servidor em código idempotente e versionado (não uma lista de comandos), para que uma execução sempre leve qualquer máquina ao estado correto.

## Quando a LLM deve consultar este cartão
- Escrever scripts de instalação ou deploy que precisam rodar mais de uma vez.
- Escolher entre DSL declarativa e linguagem completa para automação.
- Configurar balanceador/monitoramento que depende de "quais servidores existem".
- Dimensionar servidor de automação.

## Regras práticas
1. Escreva automação declarando o estado desejado ("Apache instalado, arquivo assim, serviço rodando"), não passos imperativos; rode quantas vezes quiser sem efeito colateral (idempotência). [O]
2. Notas em wiki → scripts → "tool sprawl" é o caminho natural da entropia; pule para gerência de configuração. [O]
3. Uma configuração meio aplicada é um sistema quebrado: a automação deve chegar ao estado certo em uma execução; a ordem entre recursos deve ser explícita. [O]
4. Versione a descrição da infraestrutura: vira documentação viva, auditável. [O]
5. Não edite arquivos de configuração no servidor ("in-place"); gere-os a partir de templates e dados do repositório, para que tudo possa ser recriado. [O]
6. Ao comparar escala de ferramentas "pull", pergunte o intervalo de sincronização: a taxa de mudança é a métrica que importa. [O]
7. DSL fechada limita; linguagem completa (Ruby no Chef) permite resolver o caso que ninguém previu. [O] Troca: mais poder, mais risco de complexidade. [C]
8. Ferramenta de infraestrutura deve ter muitos testes; lá havia mais código de teste que de produto. [O]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Como dev precisa de testes e CI, sysadmin precisa de automação confiável | Erros manuais crescem com o número de máquinas | 2009 | Sim |
| Gerência de configuração ainda é nova para muita empresa | Observação | 2009 | Ainda parcialmente |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Chef (chef-client, chef-solo, cookbooks) | Gerência de configuração em Ruby | Infra com servidores mutáveis; o Akita usa chef-solo com Vagrant em 2014 | Projetos pequenos com containers/PaaS [C] | Linux | Em declínio; Progress Chef [C] |
| Puppet, CFEngine | Concorrentes | Ver cartão Kanies | — | Unix | Ver cartão Kanies |
| Augeas | Editar configs in-place | — | Anti-padrão segundo Opscode | Linux | Nicho |
| AWS (API de bootstrap) | Subir servidores por API | Inspiração do Chef | — | Nuvem | Atual |
| Ansible, Terraform | [C] alternativas modernas sem agente / provisionamento declarativo | Padrão em 2026 | — | Qualquer | Atuais [C] |

## Receitas e comandos
```ruby
package "screen" do
  action :install
end
```
(Chef, 2009; a sintaxe básica de recurso continua igual.) [O]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um script de setup de servidor, a LLM deve torná-lo idempotente e versionado. [D]
- Se a equipe editar config direto no servidor, ele apontaria isso como anti-padrão. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** idempotência, estado desejado, infraestrutura versionada.
- **Concordo em parte:** "linguagem completa é melhor que DSL": o mercado foi para YAML (Ansible) e HCL (Terraform), declarativos e mais limitados, porque são mais fáceis de revisar. [C]
- **Alternativa:** para app pequeno, imagem Docker + plataforma gerenciada elimina a maior parte da gerência de configuração. [C]

## Termos explicados para o PM
- **Idempotência:** fazer de novo não muda nada se já está certo (como apertar o botão do elevador duas vezes).
- **Cookbook/recipe:** pacote de instruções do Chef para configurar um serviço.
- **Pull com splay:** cada servidor busca a config de tempos em tempos, com atraso aleatório para não chegarem todos juntos.

## Ligações
- Conversando com Luke Kanies · https://akitaonrails.com/2009/11/18/conversando-com-luke-kanies/
- [Small Bites] Vagrant + Ubuntu 14.04 + Chef Solo · https://akitaonrails.com/2014/07/28/small-bites-vagrant-ubuntu-14-04-chef-solo/
