# Conversando com John Lam (IronRuby)

- **Fonte:** https://akitaonrails.com/2007/11/12/conversando-com-john-lam-ironruby/
- **Data:** 12/11/2007 · **Tipo:** entrevista
- **Situação em 2026:** Obsoleto · o IronRuby foi abandonado pela Microsoft (~2010) e o Silverlight morreu; vale só como história e pela lição sobre suíte de especificação compartilhada.
- **Marcação:** [A] o Akita diz (ou o entrevistado, indicado) · [D] deduzido · [C] complemento seu

## Em uma frase
John Lam explica o IronRuby (Ruby sobre o DLR/CLR do .NET), que ganharia threads nativas, GC e Unicode "de graça" da plataforma, priorizando compatibilidade com o Ruby MRI e depois a integração com bibliotecas .NET.

## Quando a LLM deve consultar este cartão
- PM perguntar se dá para rodar Ruby dentro de ambiente .NET/Windows corporativo.
- Discussão sobre reimplementar uma linguagem sobre outra plataforma (JVM, CLR).

## Regras práticas
1. Para medir compatibilidade de uma reimplementação, rode aplicações reais e suítes de teste da comunidade (ex.: a especificação do Rubinius, hoje ruby/spec). [A, Lam]
2. Mantenha uma suíte de regressão de desempenho rodando sempre; facilita achar qual mudança deixou tudo lento. [A, Lam]
3. Otimize para benchmarks de nível de aplicação, não micro-benchmarks. [A, Lam]
4. Rodar Ruby sobre JVM ou CLR leva Ruby a mercados corporativos que ele não alcançaria sozinho. [A, Akita]

## Decisões e opiniões
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Java e .NET são os maiores mercados corporativos [Akita] | — | 2007 | Ainda grandes em 2026 [C] |
| Rodar sobre CLR dá threads nativas, GC de primeira e Unicode [Lam] | Herdados da plataforma | 2007 | Verdade técnica, mas projeto morreu |
| Não suportar extensões em C; portar para C# [Lam] | — | 2007 | Foi um dos motivos de pouca adoção [D] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| IronRuby | Ruby no .NET | — | Sempre (abandonado) | Windows/.NET, Mono | Obsoleto [C] |
| IronPython, DLR | Linguagens dinâmicas no .NET | — | — | .NET | IronPython segue como projeto comunitário, nicho [C] |
| Silverlight / Moonlight | Plugin de navegador | — | Sempre | Navegadores | Morto (fim do suporte em 2021) [C] |
| Mono | .NET em Linux | — | — | Linux/macOS | Substituído pelo .NET moderno multiplataforma [C] |
| Microsoft Public License | Licença aberta aprovada pela OSI | — | — | — | Existe |

## Como o Akita decidiria (heurísticas)
- Se o PM estiver preso a .NET, hoje a recomendação seria usar C#/.NET moderno ou integrar um serviço Ruby por API, não um Ruby sobre CLR. [C]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a ideia de especificação e testes compartilhados entre implementações.
- **Concordo em parte:** o otimismo com o IronRuby não se confirmou.
- **Discordo / alternativa:** para integrar Ruby e .NET, use APIs HTTP/filas entre serviços.

## Correções
| No original | Correto |
|---|---|
| "Michel e sua equipe" | Miguel (de Icaza) [C] |

## Termos explicados para o PM
- **CLR:** máquina virtual do .NET (equivalente à JVM do Java).
- **DLR:** camada sobre o CLR para linguagens dinâmicas.
- **Micro-benchmark:** teste de velocidade de um trecho minúsculo, que pouco diz sobre o sistema real.

## Ligações
- "Conversando com Ola Bini" (JRuby); "Conversando com Evan Phoenix" (Rubinius), mesmo lote.
