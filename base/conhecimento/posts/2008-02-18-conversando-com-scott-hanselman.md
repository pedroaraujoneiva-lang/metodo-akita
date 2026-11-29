# Conversando com Scott Hanselman

- **Fonte:** https://akitaonrails.com/2008/02/18/conversando-com-scott-hanselman/
- **Data:** 18/02/2008 · **Tipo:** entrevista (Akita entrevista Scott Hanselman, recém-contratado pela Microsoft)
- **Situação em 2026:** Histórico · produtos citados (ASP.NET MVC CTP, Vista, IIS 7, Orcas, Mono) mudaram completamente; a postura de "experimente vários sapatos, sem flame war" é atemporal.
- **Marcação:** [A] o Akita diz · [S] Hanselman diz (resumido) · [D] deduzido · [C] complemento seu

## Em uma frase
Compare frameworks dentro do mesmo nicho, escolha o que deixa o time produtivo e feliz, e conheça outras plataformas (inclusive Microsoft) sem fanatismo.

## Quando a LLM deve consultar este cartão
- O PM pergunta se deve usar .NET/C# ou Rails/Python para web.
- Discussões "framework X vs Y" que viram torcida.
- Avaliar a Microsoft como fornecedora de stack.

## Regras práticas
1. Compare só o que é comparável: framework web com framework web; Rails não faz app desktop e tudo bem. [S]
2. Escolha o framework que deixa a equipe produtiva; não existe "reconciliar" alternativas. [S]
3. Para times ágeis com TDD, prefira frameworks MVC testáveis (na época, ASP.NET MVC em vez de WebForms). [S]
4. Bons programadores ampliam horizontes e aprendem outras plataformas; comparações técnicas sim, desafios sem sentido não. [A]
5. Não demonize empresas inteiras: grandes corporações são várias empresas médias juntas, com gente competente. [A e S]
6. Para estabilidade de sistema operacional, use drivers assinados; drivers de terceiros causam a maioria dos travamentos. [S]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Não sou fortemente contra a Microsoft | Muitos erros já resolvidos na justiça; há gente inteligente lá | 2008, auge do anti-MS | Sim; ele aprofunda isso em 2011 e 2016 |
| Rails não é perfeito, é ótimo num nicho | — | 2008 | Sim |
| Windows Server 2008 + IIS 7 não vencerá Linux+Apache no preço | Custo de licença | 2008 | Acertou: Linux domina servidores web [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ASP.NET MVC | Web MVC em C# | Times .NET | — | Windows (2008) | Evoluiu para ASP.NET Core MVC, multiplataforma [C] |
| ASP.NET WebForms | Apps corporativas com grids | Legado | Projetos novos | Windows | Legado, não existe no .NET moderno [C] |
| Mono | .NET em Linux/Mac | 2008 | — | Linux/macOS | Substituído pelo .NET (Core) oficial [C] |
| LINQ, F# | Consultas na linguagem; funcional no .NET | — | — | .NET | Atuais |
| IIS 7 + FastCGI | Servidor web Windows rodando PHP | Ambientes Windows | Rails em produção | Windows Server | IIS vivo, nicho corporativo [C] |
| Windows Vista | Desktop | — | — | Windows | Obsoleto |
| Amazon S3, EC2, SimpleDB | Nuvem | — | — | AWS | S3/EC2 atuais; SimpleDB legado [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM ouvir que "Microsoft é do mal", ele pediria critério técnico e de custo, não ideologia. [D]
- Se a equipe já domina .NET, ele não forçaria troca para Rails só por gosto. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** escolha por produtividade e nicho; aprender outras plataformas.
- **Concordo em parte:** a previsão de Hanselman de que "a computação vai para a nuvem" se realizou; "Skynet em órbita" não. [C]

## Termos explicados para o PM
- **MVC:** separar dados (Model), telas (View) e lógica de controle (Controller).
- **FUD:** medo, incerteza e dúvida espalhados para desacreditar uma alternativa.
- **TDD:** escrever o teste antes do código.

## Ligações
- Hanselminutes: Entrevista com David Hansson e Martin Fowler · https://akitaonrails.com/2007/07/08/hanselminutes-entrevista-com-david-hansson-e-martin-fowler/
- [Off-Topic] Desmistificando a Microsoft do "Mal" · https://akitaonrails.com/2011/02/20/off-topic-desmistificando-a-microsoft-do-mal/
