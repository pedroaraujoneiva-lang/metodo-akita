# [Small Bite] Session Injection Challenge

- **Fonte:** https://akitaonrails.com/2014/08/28/small-bite-session-injection-challenge/
- **Data:** 28/08/2014 · **Tipo:** tutorial (solução de desafio de segurança)
- **Situação em 2026:** Atual (lições) · as lições (nunca usar parâmetro de URL como chave de sessão; conversões implícitas de string para inteiro; usar biblioteca de autenticação madura) valem. Detalhes mudaram: Rails moderno não guarda o token CSRF da mesma forma e `render :text` virou `render plain:`.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Um controller que lia `session[params[:token]]` permitia virar admin: a sessão já contém chaves padrão (`_csrf_token`), e `User.find("1abc")` vira `find(1)`; nunca confie em parâmetros de URL.

## Quando a LLM deve consultar este cartão
- Implementar redefinição de senha, login ou qualquer fluxo com tokens.
- Revisar código que usa parâmetros como chave de busca.

## Regras práticas
1. Nunca use um parâmetro vindo do usuário como chave para ler a sessão; a sessão tem valores padrão que o atacante pode mirar. [A]
2. Nunca confie em parâmetros de URL. [A]
3. Cuidado com conversões implícitas: `"1abcd".to_i == 1`, e `find` aceita strings assim. Valide formato (ex.: `Integer(param)` estrito). [A ideia · C técnica]
4. Use bibliotecas de autenticação maduras (Devise ou o gerador nativo do Rails 8) em vez de fluxo caseiro. [A, atualizado]
5. Não guarde senha em texto puro (o exemplo compara `params[:password] == user.password`). [D/C]
6. Tokens de reset devem ser aleatórios, de uso único e com validade. [C]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| O vetor veio de código do mundo real | Desafio de joernchen | 2014 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Mechanize | Automatizar navegação | Scripts de teste | — | Ruby | Atual |
| Devise | Autenticação | Apps Rails | — | Rails | Atual |
| RubyTapas | Screencasts Ruby | Aprender conversões | — | Web | Existe [C] |

## Como o Akita decidiria (heurísticas)
- Se a LLM for criar um fluxo de "esqueci minha senha", use biblioteca pronta e tokens seguros, nunca lógica caseira com sessão. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** integralmente. Também há outro bug: o `render :text => "censored"` sem `return` levaria a double render. [D]

## Correções
| No original | Correto |
|---|---|
| "ele ignora o que não é string" | Ignora o que não é **dígito** a partir do primeiro caractere não numérico [D] |
| "Coersion" | Coercion |

## Termos explicados para o PM
- **Sessão:** "memória" do servidor sobre um visitante entre páginas.
- **Token CSRF:** código que prova que o formulário veio do próprio site.
- **Conversão implícita:** a linguagem transforma um tipo em outro sozinha, às vezes de forma perigosa.

## Ligações
- [Small Bite] Brincando com Metasploit — https://akitaonrails.com/2014/08/27/small-bite-brincando-com-metasploit/
- Segurança em Rails — https://akitaonrails.com/2014/05/22/seguranca-em-rails/
