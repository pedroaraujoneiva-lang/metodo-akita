# Conversando com Luis Lavena (Ruby no Windows)

- **Fonte:** https://akitaonrails.com/2008/07/02/conversando-com-luis-lavena-ruby-on-windows/
- **Data:** 02/07/2008 · **Tipo:** entrevista
- **Situação em 2026:** Datado · os problemas de 2008 (build VC6, One-Click Installer) foram resolvidos pelo RubyInstaller com MinGW/MSYS2 e DevKit, que Lavena anunciava aqui; as lições sobre portabilidade (não supor ambiente, caminhos fixos, extensões em C) continuam valendo.
- **Marcação:** [A] o Akita diz (ou o entrevistado, indicado) · [D] deduzido · [C] complemento seu

## Em uma frase
Rodar Ruby no Windows é difícil por causa de runtimes C diferentes, gems com extensões nativas e I/O mais lento; Lavena trocou o Visual C por MinGW, criou o DevKit e pede mais colaboradores, enquanto o Akita lembra que a maioria dos devs brasileiros está presa ao Windows.

## Quando a LLM deve consultar este cartão
- PM usa Windows e quer programar em Ruby/Rails.
- Escrever gem ou script que precisa rodar em Windows, Linux e macOS.
- Decidir em qual sistema operacional desenvolver e fazer deploy de Rails.

## Regras práticas
1. Não suponha nada sobre o ambiente: evite caminhos fixos no código e dependência de ferramentas externas que podem não estar instaladas. [A, Lavena]
2. Gems com extensão em C precisam de binário para Windows ou de um compilador (DevKit/MSYS2) instalado. [A] (hoje: RubyInstaller "with DevKit" [C])
3. Em scripts, declare dependências explicitamente (`require`), em vez de mágica de variável de ambiente (`RUBYOPT=rubygems`). [A, Lavena] (no Ruby 1.9+ o RubyGems já vem carregado [C])
4. Para medir desempenho entre plataformas, use benchmark que exercite CPU (ex.: resolvedor de sudoku), separado do que depende de I/O. [A, Lavena]
5. Windows pode rodar Rails em empresas (lado a lado com IIS, como serviço), mas I/O e builds são mais lentos que no Linux. [A, Lavena]
6. Não tenha vergonha de usar Windows; ele facilita entrar em ambientes corporativos. [A, Lavena]

## Decisões e opiniões
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| ~90% dos devs brasileiros estão presos ao Windows [Akita] | Barreiras econômicas e de idioma | 2008 | Mudou; hoje há WSL2 [C] |
| A comunidade Ruby quase não se importa com Windows [Akita] | Poucos mantenedores | 2008 | Melhorou com RubyInstaller, mas Linux/macOS seguem preferidos [C] |
| MinGW é melhor que Visual Studio para compilar Ruby [Lavena] | Licença, CRT, ferramentas tipo Linux | 2008 | Sim: RubyInstaller usa MSYS2/MinGW (UCRT) [C] |
| Java/J2EE é caro demais para clientes argentinos [Lavena] | Orçamentos pequenos | 2008 | Contexto da época |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| RubyInstaller (ex-One-Click Installer) + DevKit | Instalar Ruby no Windows | Ruby nativo no Windows | Rails sério: prefira WSL2 [C] | Windows | Ativo (MSYS2) [C] |
| MinGW / MSYS2 | Compilar extensões C no Windows | Gems nativas | — | Windows | Ativo [C] |
| Visual Studio (VC6) | Build antigo do Ruby | — | Sempre | Windows | Obsoleto para Ruby [C] |
| mongrel_service, IIS FastCGI | Rails como serviço no Windows | — | — | Windows | Obsoletos [C] |
| RubySpec / MSpec | Testar compatibilidade | Implementações | — | Qualquer | ruby/spec ativo [C] |
| Komodo Edit, Programmer's Notepad, Intype, NetBeans | Editores | — | — | Windows | Superados por VS Code/RubyMine [C] |
| WSL2 | Linux dentro do Windows | Dev Ruby/Rails em máquina Windows | — | Windows 10/11 | Recomendação padrão hoje [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM usa Windows, a LLM deve indicar desenvolver Rails dentro do WSL2 (Linux) e fazer deploy em Linux; Ruby nativo no Windows serve para scripts. [C, coerente com a ênfase do Akita em Linux para servidores — conferir cartões do lote de Linux]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** portabilidade e "não suponha o ambiente".
- **Concordo em parte:** "documentação é superestimada" (brincadeira do Lavena); para projeto com colaboradores, documentação mínima é essencial.
- **Discordo / alternativa:** em 2026, desenvolver Rails nativo no Windows ainda tem atritos (gems nativas, desempenho de arquivos); WSL2 ou contêiner de desenvolvimento resolvem. [C]

## Termos explicados para o PM
- **CRT (C runtime):** biblioteca básica que programas em C usam para arquivos, memória e tela; versões diferentes não se misturam bem.
- **Extensão nativa:** parte de uma gem escrita em C que precisa ser compilada para cada sistema.
- **WSL2:** recurso do Windows que roda um Linux de verdade lado a lado.

## Ligações
- "IIS 8 finalmente ganha um módulo de Proxy-Reverso! E como executar Rails sobre JRuby no Windows!" (2015, mesmo lote).
