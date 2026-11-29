# [Objective-C] Distribuindo sua Static Library

- **Fonte:** https://akitaonrails.com/2011/04/24/objective-c-distributing-your-static-library/
- **Data:** 24/04/2011 · **Tipo:** tutorial
- **Situação em 2026:** Obsoleto · `lipo` com i386+ARM foi substituído por XCFrameworks (o simulador hoje roda em ARM nos Macs Apple Silicon, e lipo não distingue simulador de device na mesma arquitetura). A explicação de simulador × emulador e de fat binaries é história útil.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Para distribuir uma biblioteca iOS, compile uma versão por arquitetura (device e simulador), junte num binário universal e entregue com os headers públicos num zip.

## Quando a LLM deve consultar este cartão
- Entender a diferença entre simulador e emulador.
- Empacotar código reutilizável para outros projetos.
- Legado com `lipo`/fat binaries.

## Regras práticas
1. Ao distribuir binários, entregue todas as arquiteturas que o consumidor vai usar, num pacote só, com os headers públicos. [A] Hoje: XCFramework ou Swift Package. [C]
2. Automatize o empacotamento num target/script (criar pasta, juntar binários, copiar headers, zipar). [A]
3. Ao duplicar targets, ajuste as dependências para apontar para as cópias certas. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| O iPhone Simulator é rápido porque compila nativo para o Mac, não emula ARM | Simulador ≠ emulador | 2011 | Sim (hoje nativo em ARM nos Macs M) [C] |
| Fat binaries vêm da NeXT; Apple os renomeou Universal | História | 2011 | Sim (voltaram na transição para Apple Silicon) [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| `lipo` | Juntar binários de arquiteturas | Binários macOS universais | Simulador+device iOS (use XCFramework) [C] | macOS | Atual (uso restrito) |
| `ditto` | Copiar/zipar no macOS | Scripts de build | — | macOS | Atual |
| VMware/Parallels, VT-x | Virtualização da mesma arquitetura | — | — | — | Atuais |

## Receitas e comandos
```bash
mkdir -p "${TARGET_BUILD_DIR}/../Rubyfication"
lipo -create device/libRubyfication.a simulator/libRubyfication.a -output libRubyfication.a   # original: "lipo create" sem hífen
ditto -c -k --keepParent Rubyfication Rubyfication.zip                                     # original: "ditto c"
# 2026: xcodebuild -create-xcframework -library ... -headers ... -output Rubyfication.xcframework [C]
```

## Como o Akita decidiria (heurísticas)
- Para reaproveitar código entre projetos, ele empacotaria como biblioteca versionada e automatizada. [D]

## Leitura crítica (perspectiva de 2026)
- Conteúdo técnico obsoleto; mantenha só os conceitos. [C]

## Correções
| No original | Correto |
|---|---|
| `lipo create`, `ditto c` | `lipo -create`, `ditto -c` (hífens perdidos) |
| Script junta os binários `libRubyfication.a` de `Debug-iphoneos` e `Debug-iphonesimulator` | O target SIM gera `libRubyficationSimulator.a`; confira os nomes reais [D] |

## Termos explicados para o PM
- **Simulador vs emulador:** simulador roda uma versão do sistema compilada para o computador; emulador imita outro processador (lento).
- **Fat/universal binary:** um arquivo com versões para vários processadores.
- **XCFramework:** formato moderno da Apple para distribuir bibliotecas.

## Ligações
- [Objective-C] Categories, Static Libraries e Pegadinhas — https://akitaonrails.com/2011/04/23/objective-c-categories-static-libraries-and-gotchas/
