# IIS 8 finalmente ganha um módulo de Proxy-Reverso! E como executar Rails sobre JRuby no Windows!

- **Fonte:** https://akitaonrails.com/2015/02/16/iis-8-finalmente-ganha-um-modulo-de-proxy-reverso-e-como-executar-rails-sobre-jruby-no-windows/ (código: github.com/akitaonrails/jruby_windows_demo)
- **Data:** 16/02/2015 · **Tipo:** tutorial + opinião
- **Situação em 2026:** Datado · versões (Rails 4.1, JRuby 1.7, IIS 8) envelheceram e hoje existe WSL2 e contêineres no Windows; mas o raciocínio central sobre **Ruby × Windows** continua o mais claro do acervo: se precisa ficar no Windows, fique em .NET; se precisa de Rails em servidor Windows, use JRuby atrás do IIS.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Linguagens de script como Ruby, PHP, Python e Perl dependem do sistema operacional e nunca serão tão boas no Windows quanto no Linux/macOS (o Windows não tem `fork()`, essencial para Puma/Unicorn); quem precisa ficar no Windows deve usar .NET, e quem precisa de Rails num servidor Windows deve rodar JRuby + Puma atrás do IIS com o HttpPlatformHandler.

## Quando a LLM deve consultar este cartão
- **Escolher linguagem/stack quando o servidor é Windows.**
- Empresa com infraestrutura Microsoft (IIS, SQL Server, AD) quer um app Rails.
- Explicar por que Ruby "funciona pior" no Windows.

## Regras práticas
1. Se o projeto precisa permanecer na plataforma Windows (integração com BizTalk, Exchange, SharePoint, AD), fique na stack .NET (hoje ASP.NET Core). [A]
2. Trocar de .NET para Ruby/Python/PHP é trocar também de sistema operacional e de forma de trabalhar. [A]
3. Ruby no Windows nunca será tão bom quanto no Linux/macOS: extensões nativas, I/O e falta de `fork()`. [A]
4. Se for obrigatório rodar Rails em servidor Windows, use **JRuby** (a JVM abstrai o SO e dá threads reais) com **Puma**, drivers JDBC para o banco (ex.: SQL Server) e `jruby-openssl` + `tzinfo-data`. [A]
5. Para várias apps de linguagens diferentes na mesma máquina, use proxy reverso (no IIS, HttpPlatformHandler; no Linux, Nginx). [A]
6. Rails pode rodar em subpasta (`relative_url_root` + `map` no `config.ru`). [A]
7. Gere um `SECRET_KEY_BASE` próprio para cada app (`rake secret`). [A]
8. A primeira requisição no JRuby é lenta (aquecimento da JVM); depois fica rápido. [A]
9. Saber o básico de outras linguagens permite aproveitar apps prontos (WordPress, Redmine, Discourse) em vez de refazê-los. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Ruby no Windows nunca será tão bom quanto no Linux/OS X | Dependência do SO, sem `fork` | 2015 | Sim para Ruby nativo; WSL2 contorna rodando Linux [C] |
| PHP é o que tem mais wrappers para Windows, Python em seguida, Ruby por último | Histórico | 2015 | Em grande parte sim [C] |
| Microsoft atrasou proxy reverso no IIS para manter tudo dentro dela | "Teoria da conspiração" | 2015 | Opinião |
| JRuby dá melhor desempenho e multithreading real | JVM | 2015 | JRuby ainda tem threads reais; CRuby com YJIT reduziu a diferença de velocidade [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| .NET (ASP.NET MVC, WCF, WPF) | Stack Microsoft | Ficar no Windows/ecossistema Microsoft | Quando o time e servidores são Linux | Windows (hoje .NET roda também em Linux) [C] | Ativo (.NET 8/9) [C] |
| JRuby + Puma | Rails na JVM | Servidor Windows ou ambiente Java | Gems com extensão C sem equivalente Java | Qualquer SO com JVM | Ativo (JRuby 9.4/10) [C] |
| IIS 8 + HttpPlatformHandler | Proxy reverso no Windows | Apps não-.NET atrás do IIS | — | Windows Server | Substituído pelo ASP.NET Core Module/ARR [C] |
| SQL Server + activerecord-jdbcmssql-adapter | Banco Microsoft | Empresa já usa SQL Server | — | Windows/Linux | Adapter atual: activerecord-sqlserver-adapter (CRuby) [C] |
| Unicorn, Thin | Servidores que dependem de `fork` | Linux | Windows | Linux | Unicorn/Thin obsoletos [C] |
| WSL2 | Linux dentro do Windows | Dev Ruby/Rails em máquina Windows | Produção em Windows Server | Windows 10/11 | Recomendação atual [C] |

## Receitas e comandos
```ruby
# config.ru: Rails numa subpasta
Rails.application.config.relative_url_root = "/rails"
map Rails.application.config.relative_url_root || "/" do
  run Rails.application
end
```
```bash
jruby -S bundle install
jruby -S rake db:migrate db:seed
jruby -S rake secret
```

## Como o Akita decidiria (heurísticas)
- Servidor e time Windows, integração Microsoft pesada: .NET. [A]
- Precisa de Rails mas o servidor é Windows: JRuby + Puma atrás do IIS. [A]
- Liberdade de escolher o servidor: Rails em Linux. [D]
- Máquina de desenvolvimento Windows: (2026) WSL2 ou contêiner. [C]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a análise de que linguagens de script vivem melhor em Unix; "fique no .NET se precisa do Windows".
- **Concordo em parte:** JRuby continua viável, mas é nicho; hoje é mais comum rodar Rails em contêiner Linux, inclusive em hosts Windows ou em nuvem.
- **Discordo / alternativa:** o exemplo coloca senha (`sa`/`abcd1234`) e `SECRET_KEY_BASE` direto em arquivos; use variáveis de ambiente/credenciais e nunca o usuário `sa`. [C]

## Correções
| No original | Correto |
|---|---|
| "WCF para web services" | Hoje ASP.NET Core Web API/gRPC [C] |
| "Rhino como runtime Javascript no lugar do V8" | Rhino ainda existe mas é lento; com importmap nem é preciso runtime JS [C] |

## Termos explicados para o PM
- **Proxy reverso:** servidor na frente que recebe as requisições e repassa para o app certo.
- **`fork()`:** chamada do Unix que clona um processo; servidores Ruby usam para criar vários trabalhadores rapidamente.
- **JDBC:** padrão Java para conectar a bancos de dados.

## Ligações
- "Conversando com Luis Lavena (Ruby no Windows)" (2008), "Conversando com Ola Bini (JRuby)" (2007), "Interviewed by FiveRuns" (2008), mesmo lote.
