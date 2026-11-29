# Grades curriculares de 10 universidades brasileiras (Computação): base para o painel de estudos

> Gerado em 28/11/2026. Fontes oficiais abertas uma a uma (PPCs, catálogos, páginas de curso). O CSV com todas as disciplinas está em `disciplinas-por-universidade.csv`, na mesma pasta.
> Objetivo: servir de referência para o painel de estudos de um aluno de Engenharia de Software (EAD, Cruzeiro do Sul).

## 1. Quem entrou e o que mudou na lista original

| # | Universidade | Curso | Currículo | Semestres | Carga horária | Situação |
|---|---|---|---|---|---|---|
| 1 | UnB (FCTE/FGA Gama) | Eng. de Software | PPC 2024 | 10 | 3.525 h | OK (lido via WebFetch) |
| 2 | UFG (INF) | Eng. de Software | PPC 2024 | 9 | 3.200 h | OK |
| 3 | UFC Quixadá | Eng. de Software | 2019.1 | 8 | 3.200 h | **Parcial:** semestres 2 a 6 sem atribuição |
| 4 | UTFPR **Dois Vizinhos** | Eng. de Software | PPC 2022 | 8 | 3.200 h | Troca de câmpus (Cornélio Procópio exige captcha); 8º período a conferir |
| 5 | **UFMS** (FACOM) — no lugar da PUCRS | Eng. de Software | Grade 2023 | 8 | não informada | Substituta |
| 6 | **UFCA** — no lugar da PUC Minas | Eng. de Software | PPC 2024 | 8 | 3.200 h | Substituta |
| 7 | USP (IME) | Ciência da Computação (BCC) | 45052 / catálogo 2025 | 8 | 3.525 h | OK |
| 8 | Unicamp (IC, curso 42) | Ciência da Computação (noturno) | Catálogo 2026 | 10 | 3.210 h + 330 h de extensão | OK |
| 9 | UFMG (DCC) | Ciência da Computação | Versão 2024 | 10 (na grade) | 3.210 h | OK (grade oficial em imagem) |
| 10 | UFPE (CIn) | Ciência da Computação | 2024 | 9 | 3.200 h | OK |

**Fontes que falharam:**
- **PUCRS:** portal.pucrs.br bloqueia acesso automatizado (Cloudflare e robots.txt). As páginas "technology" em inglês também estão bloqueadas, e não há PDF público do currículo de ES. Substituída pela UFMS.
- **PUC Minas:** não achei matriz oficial pública da Engenharia de Software (BH). O único PDF encontrado (pucpcaldas.br) é de um curso de ADS de 5 períodos. Substituída pela UFCA.
- **UTFPR Cornélio Procópio:** a matriz só aparece no sistema acadêmico (sistemas2.utfpr.edu.br), que pede hCaptcha. Usei o outro câmpus permitido, Dois Vizinhos (PPC 2022).
- **UFC Quixadá:** o site tem certificado TLS incompleto (o curl recusa). O fluxograma oficial foi lido via WebFetch, mas é gráfico e as colunas se perdem: só o 1º e o 7º/8º semestres saíram atribuídos com segurança.
- **USP JupiterWeb:** a grade passou a carregar por JavaScript e vem vazia. Usei o Catálogo de Graduação 2025 do IME, que é oficial.
- **UnB:** o download direto do PPC deu 403. O conteúdo foi lido via WebFetch (resumidor automático da Tabela 41), então convém conferir os nomes no PDF.

## 2. Método

1. Para cada curso, registrei as disciplinas **obrigatórias** no semestre do fluxo sugerido, com o nome como está na fonte. Optativas, eletivas e "núcleo livre" ficaram de fora. TCC, estágio e extensão entram como "Atividade integradora".
2. Cada disciplina foi mapeada para uma ou mais **disciplinas canônicas**. Exemplo: "Algoritmos e Estruturas de Dados I" (USP), "Estruturas de Dados" (Unicamp) e "Estrutura de Dados" (UFCA) viram *Estruturas de Dados*. Disciplinas híbridas contam para as duas canônicas, como "Arquitetura de Computadores e Sistemas Operacionais" (UFPE) ou "Sistemas Operacionais e Redes" (UFG).
3. **Presença:** a canônica conta 1 vez por universidade. **Semestre:** vale o da primeira ocorrência. A **mediana**, o **mínimo** e o **máximo** usam os semestres reais. A **mediana normalizada** converte cursos de 9 e 10 semestres para uma escala de 8, pela fórmula `1 + (s-1)·7/(N-1)`. A UFC Quixadá entra na contagem de presença, mas não nas estatísticas de semestre das disciplinas do 2º ao 6º.
4. Áreas usadas: Base (fundamentos de computação), Matemática, Programação, Engenharia de Software, Sistemas/Infra, Dados, IA, Humanas/Gestão. Também usei duas áreas auxiliares, "Atividade integradora" (TCC/estágio/extensão) e "Outros" (formação geral de engenharia da UnB). Física entra em Matemática, como ciência básica.

## 3. Grades por universidade
### 1. UnB — Engenharia de Software (FCTE/FGA, Gama)

- **Currículo/versão:** PPC 2024 (3ª versão; capa 2023, aprovado dez/2024)
- **Semestres (fluxo sugerido):** 10
- **Carga horária total:** 3.525 h (2.985 h obrigatórias + 540 h optativas)
- **Fonte oficial aberta:** https://software.unb.br/images/ESW/PPC_Software_2024_12_16.pdf
- **Observação:** Lido via WebFetch (PDF de ~500 mil caracteres; acesso direto bloqueado com 403). Lista extraída da Tabela 41 do PPC por um resumidor automático; conferir nomes no PDF antes de publicar. A fonte usa MAIÚSCULAS; aqui os nomes foram passados para caixa normal, com acentos.

| Semestre | Disciplinas obrigatórias (nome como na fonte) |
|---|---|
| 1 | Engenharia e Ambiente; Introdução à Engenharia; Desenho Industrial Assistido por Computador; Cálculo 1; Algoritmos e Programação de Computadores |
| 2 | Probabilidade e Estatística Aplicado a Engenharia; Física 1; Física 1 Experimental; Introdução à Álgebra Linear; Cálculo 2 |
| 3 | Engenharia Econômica; Orientação a Objetos; Métodos Numéricos para Engenharia; Humanidades e Cidadania; Prática de Eletrônica Digital 1; Teoria de Eletrônica Digital 1; Matemática Discreta 1 |
| 4 | Matemática Discreta 2; Métodos de Desenvolvimento de Software; Fundamentos de Arquitetura de Computadores; Estruturas de Dados 1; Projeto Integrador de Engenharia 1; Gestão da Produção e Qualidade |
| 5 | Compiladores 1; Estruturas de Dados 2; Sistemas de Banco de Dados 1; Fundamentos de Sistemas Operacionais; Requisitos de Software; Interação Humano Computador |
| 6 | Sistemas de Banco de Dados 2; Arquitetura e Desenho de Software; Fundamentos de Redes de Computadores; Testes de Software; Qualidade de Software 1; Projeto de Algoritmos |
| 7 | Fundamentos de Sistemas Embarcados; Paradigmas de Programação; Programação para Sistemas Paralelos e Distribuídos; Técnicas de Programação em Plataformas Emergentes |
| 8 | Estágio Supervisionado; Engenharia de Produto de Software; Gerência de Configuração e Evolução de Software |
| 9 | Trabalho de Conclusão de Curso 1; Projeto Integrador de Engenharia 2 |
| 10 | Trabalho de Conclusão de Curso 2; Atividade de Extensão Eng. de Software |

### 2. UFG — Engenharia de Software (INF, Goiânia)

- **Currículo/versão:** PPC 2024
- **Semestres (fluxo sugerido):** 9
- **Carga horária total:** 3.200 h (3.008 h em disciplinas + 192 h de atividades complementares)
- **Fonte oficial aberta:** https://files.cercomp.ufg.br/weby/up/1218/o/PPC-BES-2024-disponivel-a-PROGRAD-21-11-24.pdf
- **Observação:** Quadro 2 do PPC (matriz curricular na forma de fluxo sugerido).

| Semestre | Disciplinas obrigatórias (nome como na fonte) |
|---|---|
| 1 | Introdução à Engenharia de Software; Metodologia Científica; Introdução à Programação; Software, Empreendedorismo e Sociedade |
| 2 | Algoritmos e Estruturas de Dados 1; Arquitetura de Computadores; Probabilidade e Estatística; Processos de Engenharia de Software; Modelagem de Software |
| 3 | Algoritmos e Estruturas de Dados 2; Gerência de Projeto de Software; Programação Orientada a Objetos; Introdução à Matemática para Computação; Requisitos de Software |
| 4 | Banco de Dados; Sistemas Operacionais e Redes; Linguagens e Paradigmas de Programação; Projeto de Software; Análise e Projeto de Algoritmos |
| 5 | Arquitetura de Software; Banco de Dados Avançado; Gerência de Configuração de Software; Implementação e Integração de Software; Interação Humano-Computador |
| 6 | Domínios de Software; Manutenção de Software; Mercado e Economia de Software; Software para Persistência de Dados; Implantação e Entrega de Software |
| 7 | Teste de Software; Processos de Qualidade de Software; Software Concorrente e Distribuído; Software para Dispositivos Móveis |
| 8 | Engenharia de Software Experimental; Gestão de Segurança da Informação; Governança e Gestão de Serviços de Software; Software para Sistemas Ubíquos |
| 9 | Prática em Engenharia de Software |

### 3. UFC Quixadá — Engenharia de Software (Campus Quixadá)

- **Currículo/versão:** Currículo 2019.1 (fluxograma publicado em 2023)
- **Semestres (fluxo sugerido):** 8
- **Carga horária total:** 3.200 h (1.920 h obrigatórias, 576 h optativas, 320 h estágio, 128 h TCC, 256 h complementares)
- **Fonte oficial aberta:** https://es.quixada.ufc.br/wp-content/uploads/2023/05/Fluxograma-ES-2023.pdf
- **Observação:** Fluxograma gráfico: o texto extraído perde as colunas. Só o 1º e o 7º/8º semestres foram atribuídos com segurança; as demais obrigatórias aparecem como "2-6" (sem semestre). O fluxograma informa 5/6/6/5/5 obrigatórias do 2º ao 6º semestre.

| Semestre | Disciplinas obrigatórias (nome como na fonte) |
|---|---|
| 1 | Introdução à Eng. de Software (QXD0236); Fund. de Programação (QXD0001); Matemática Básica (QXD0056); Ética, Direito e Legislação (QXD0103); Projeto Integrado em Engenharia de Software I (QXD0237) |
| 2–6 (sem atribuição) | Fund. de Banco de Dados (QXD0011); Projeto Integrado em Engenharia de Software II (QXD0238); Projeto Integrado em Engenharia de Software III (QXD0239); Projeto Detalhado de Software (QXD0058); Projeto e Análise de Algoritmos (QXD0041); Programação Orient. a Objetos (QXD0007); Arquitetura de Computadores (QXD0005); Processos de Software (QXD0060); Matemática Discreta (QXD0008); Probabilidade e Estatística (QXD0012); Lógica para a Computação (QXD0017); Estrutura de Dados (QXD0010); Linguagens de Programação (QXD0016); Análise e Projeto de Sistemas (QXD0014); Desenvol. Soft. para Web (QXD0020); Desenvol. Soft. p/ Disp. Móveis (QXD0102); Redes de Computadores (QXD0021); Arquitetura de Software (QXD0064); Qualidade de Software (QXD0042); Gerência de Projetos de Software (QXD0023); Verificação e Validação (QXD0063); Requisitos de Software (QXD0061); Interação Humano-Computador (QXD0221); Sistemas Operacionais (QXD0013); Empreendedorismo (QXD0029) |
| 7 | Gerência de Configuração (QXD0066); TCC I (QXD0111); Estágio Supervisionado I (QXD0104) |
| 8 | TCC II (QXD0112); Estágio Supervisionado II (QXD0105) |

### 4. UTFPR Dois Vizinhos — Engenharia de Software (Câmpus Dois Vizinhos)

- **Currículo/versão:** PPC 2022 (30/07/2022)
- **Semestres (fluxo sugerido):** 8
- **Carga horária total:** 3.200 h-relógio (2.475 h obrigatórias, 225 h optativas, 400 h estágio, TCC 2, 40 h complementares)
- **Fonte oficial aberta:** https://coens.dv.utfpr.edu.br/site/wp-content/uploads/2023/03/PPC_COENS_2022.pdf
- **Observação:** Substitui Cornélio Procópio: a matriz de CP só existe no sistema da UTFPR, que exige captcha. Lido via WebFetch; o 8º período veio com texto embaralhado (nomes prováveis, cargas não conferidas).

| Semestre | Disciplinas obrigatórias (nome como na fonte) |
|---|---|
| 1 | Algoritmos 1; Matemática Discreta; Lógica para Computação; Letramento Acadêmico; Fundamentos para Engenharia de Software |
| 2 | Organização de Computadores; Algoritmos 2; Álgebra Linear; Banco de Dados 1; Processo de Produção de Software; Requisitos de Software |
| 3 | Banco de Dados 2; Algoritmos e Estrutura de Dados 1; Gerência de Configuração de Software; Gestão de Pessoas; Modelagem de Software; Programação Orientada a Objetos |
| 4 | Arquitetura de Software; Algoritmos e Estrutura de Dados 2; Ética, Normas e Postura Profissional; Programação para Web 1; Redes de Computadores; Sistemas Operacionais |
| 5 | Empreendedorismo e Inovação; Fábrica de Software 1; Gestão de Projeto de Software; Interação Humano-Computador; Programação para Dispositivos Móveis; Programação para Web 2 |
| 6 | Fábrica de Software 2; Fundamentos de Sistemas Inteligentes; Metodologia de Pesquisa; Manutenção de Software; Probabilidade e Estatística; Teste de Software |
| 7 | Programação Concorrente; Paradigmas de Programação; Qualidade de Software; Sistemas Inteligentes Aplicados à Engenharia de Software; Trabalho de Conclusão de Curso 1; Design de Software |
| 8 | Mercado Produtor de Software (texto da fonte embaralhado; conferir); Segurança e Auditoria de Sistemas (conferir); Integração Contínua (conferir); Trabalho de Conclusão de Curso 2 |

### 5. UFMS — Engenharia de Software (FACOM, Campo Grande)

- **Currículo/versão:** Grade 2023
- **Semestres (fluxo sugerido):** 8
- **Carga horária total:** Não informada no fluxograma (só 276 h de atividades complementares e 272 h de optativas)
- **Fonte oficial aberta:** https://www.facom.ufms.br/wp-content/uploads/2023/02/Grade-ES-2023-completa.pdf
- **Observação:** Substitui a PUCRS: portal.pucrs.br bloqueia acesso automatizado (Cloudflare/robots) e não achei PDF oficial do currículo de ES.

| Semestre | Disciplinas obrigatórias (nome como na fonte) |
|---|---|
| 1 | Fundamentos Matemáticos para Computação; Fundamentos da Administração; Algoritmos e Programação I; Estatística; Introdução à Computação; Introdução à Engenharia de Software |
| 2 | Algoritmos e Programação II; Banco de Dados; Linguagem de Programação OO; Modelagem de Processos de Negócio; Interação Humano-Computador |
| 3 | Estruturas de Dados; Organização de Computadores; Análise e Projeto de Software OO; Gerência de Projetos; Engenharia de Requisitos |
| 4 | Implementação Algorítmica; Introdução a Sistemas Operacionais; Laboratório de Banco de Dados; Programação para Web; Arquitetura de Software; Melhoria de Processos de Software |
| 5 | Fundamentos de Redes de Computadores; Programação para Dispositivos Móveis; Validação, Verificação e Teste de Software; Gerência de Configuração de Software; Medição de Software |
| 6 | Computação Distribuída; Inteligência Artificial; Técnicas Avançadas de Desenvolvimento de Software; Manutenção de Software; Engenharia de Software Experimental |
| 7 | Computação e Sociedade; Prática em Desenvolvimento de Software I |
| 8 | Empreendedorismo e Inovação; Prática em Desenvolvimento de Software II |

### 6. UFCA — Engenharia de Software (CCT, Juazeiro do Norte)

- **Currículo/versão:** PPC 2024 (início 2025.1)
- **Semestres (fluxo sugerido):** 8
- **Carga horária total:** 3.200 h
- **Fonte oficial aberta:** https://documentos.ufca.edu.br/doc/cct-ufca-projeto-pedagogico-do-curso-engenharia-de-software-2024
- **Observação:** Substitui a PUC Minas: não achei matriz oficial pública da ES da PUC Minas (só a ADS de Poços de Caldas). Seção 5.8 do PPC.

| Semestre | Disciplinas obrigatórias (nome como na fonte) |
|---|---|
| 1 | Fundamentos de Computação; Matemática para Computação; Fundamentos de Programação; Introdução a Engenharia de Software; Inovação, Empreendedorismo e Transformação Digital |
| 2 | Arquitetura de Computadores; Estrutura de Dados; Programação Orientada a Objetos; Banco de Dados; Processos de Software e Gestão Ágil |
| 3 | Sistemas Operacionais; Paradigmas de Programação; Interação Humano-Computador; Engenharia de Requisitos; Gerência de Configuração |
| 4 | Redes de Computadores; Desenvolvimento Back-end; Modelagem e Design de Software; Segurança da Informação; Teste de Software |
| 5 | Algoritmos e Complexidade Computacional; Desenvolvimento Front-end; Experimentação em Engenharia de Software; Arquitetura de Software; Sistemas Distribuídos |
| 6 | Qualidade e Manutenção de Software; Engenharia de Software para Dispositivos Móveis; Engenharia de Software para Web; Carreira, Negócios e Soft Skills; Computação, Ética e Sociedade |
| 7 | Metodologia Científica; Inteligência Artificial; Trabalho de Conclusão de Curso I; Estágio Supervisionado I |
| 8 | Trabalho de Conclusão de Curso II; Estágio Supervisionado II |

### 7. USP — Bacharelado em Ciência da Computação (IME)

- **Currículo/versão:** Currículo 45052 (ingressantes 2016+), Catálogo de Graduação IME 2025
- **Semestres (fluxo sugerido):** 8
- **Carga horária total:** 3.525 h (1.500 h obrigatórias; resto em eletivas, livres, TCC e 240 h AAC; 360 h de extensão)
- **Fonte oficial aberta:** https://ime.usp.br/media/catalogo_graduacao_2025.pdf
- **Observação:** O JupiterWeb (listarGradeCurricular) agora carrega por JavaScript e veio vazio; usei o catálogo oficial do IME. Do 5º semestre em diante quase tudo é optativa.

| Semestre | Disciplinas obrigatórias (nome como na fonte) |
|---|---|
| 1 | MAC0101 Integração na Universidade e na Profissão; MAC0105 Fundamentos de Matemática para a Computação; MAC0110 Introdução à Computação; MAC0329 Álgebra Booleana e Aplicações no Projeto de Arquitetura de Computadores; MAT2453 Cálculo Diferencial e Integral I; MAT0112 Vetores e Geometria |
| 2 | MAC0121 Algoritmos e Estruturas de Dados I; MAC0216 Técnicas de Programação I; MAC0239 Introdução à Lógica e Verificação de Programas; MAE0119 Introdução à Probabilidade e à Estatística; MAT2454 Cálculo Diferencial e Integral II; MAT0122 Álgebra Linear I |
| 3 | MAC0102 Caminhos no Bacharelado em Ciência da Computação; MAC0209 Modelagem e Simulação; MAC0210 Laboratório de Métodos Numéricos; MAC0323 Algoritmos e Estruturas de Dados II; MAT0236 Funções Diferenciáveis e Séries |
| 4 | MAC0316 Conceitos Fundamentais de Linguagens de Programação; MAC0338 Análise de Algoritmos; MAC0422 Sistemas Operacionais |
| 5 | MAC0350 Introdução ao Desenvolvimento de Sistemas de Software |
| 7 | FLC0474 Língua Portuguesa; MAC0499 Trabalho de Formatura Supervisionado (7º e 8º) |

### 8. Unicamp — Ciência da Computação, curso 42 (IC), noturno

- **Currículo/versão:** Catálogo 2026 (proposta para cumprimento de currículo)
- **Semestres (fluxo sugerido):** 10
- **Carga horária total:** 3.210 h (214 créditos) + 330 h de extensão
- **Fonte oficial aberta:** https://www.dac.unicamp.br/sistemas/catalogos/grad/catalogo2026/cursos/42g/sugestao.html
- **Observação:** Nomes vêm do Currículo Pleno: https://www.dac.unicamp.br/sistemas/catalogos/grad/catalogo2026/cursos/42g/curriculo.html

| Semestre | Disciplinas obrigatórias (nome como na fonte) |
|---|---|
| 1 | F 128 Física Geral I; MA111 Cálculo I; MA141 Geometria Analítica e Vetores; MC102 Algoritmos e Programação de Computadores |
| 2 | F 159 Introdução à Física Experimental I; MA211 Cálculo II; MA327 Álgebra Linear; MC009 Computação e Sociedade; MC202 Estruturas de Dados |
| 3 | MA311 Cálculo III; MC322 Programação Orientada a Objetos; MC358 Fundamentos Matemáticos da Computação; ME323 Introdução aos Modelos Probabilísticos |
| 4 | F 259 Introdução à Física Experimental II; F 328 Física Geral III; MC458 Projeto e Análise de Algoritmos I; MC536 Bancos de Dados: Teoria e Prática; MC602 Circuitos Lógicos e Organização de Computadores |
| 5 | MC404 Organização Básica de Computadores e Linguagem de Montagem; MC558 Projeto e Análise de Algoritmos II; MC656 Engenharia de Software |
| 6 | MC504 Sistemas Operacionais; MC750 Construção de Interfaces Homem-Computador; MS211 Cálculo Numérico |
| 7 | MC732 Projeto de Sistemas Computacionais; MC832 Redes de Computadores |
| 8 | CE839 Introdução à Administração para Computação; MC714 Sistemas Distribuídos; MC833 Programação de Redes de Computadores; MC921 Projeto e Construção de Compiladores |
| 9 | CE738 Economia para Engenharia |
| 10 | CE304 Direito |

### 9. UFMG — Bacharelado em Ciência da Computação (DCC)

- **Currículo/versão:** Grade curricular versão 2024
- **Semestres (fluxo sugerido):** 10
- **Carga horária total:** 3.210 h
- **Fonte oficial aberta:** https://dcc.ufmg.br/wp-content/uploads/Grade-de-disciplinas-obrigatorias-do-BCC.png
- **Observação:** Imagem oficial publicada em https://dcc.ufmg.br/estrutura-curricular-do-bacharelado-em-ciencia-da-computacao/ . Do 1º ao 3º período é o tronco comum com Sistemas de Informação. A grade mostra obrigatórias até o 10º período.

| Semestre | Disciplinas obrigatórias (nome como na fonte) |
|---|---|
| 1 | DCC203 Programação e Desenvolvimento de Software I; DCC638 Introdução à Lógica Computacional; DCCXXX Introdução à Computação; MAT038 Geometria Analítica e Álgebra Linear; ECN140 Introdução à Economia |
| 2 | DCC219 Programação e Desenvolvimento de Software II; DCC114 Introdução a Sistemas Lógicos; DCC216 Matemática Discreta; MAT001 Cálculo Diferencial e Integral I; CAD103 Administração TGA (EAD) |
| 3 | DCC221 Estruturas de Dados; DCC222 Introdução à Bancos de Dados; DCC639 Álgebra Linear Computacional; MAT039 Cálculo Diferencial e Integral II; EST032 Probabilidade |
| 4 | DCC206 Algoritmos I; DCC006 Organização de Computadores I; DCC129 Fundamentos da Teoria da Computação; MAT034 Álgebra A; DCC212 Introdução à Ciência dos Dados |
| 5 | DCC207 Algoritmos II; DCC024 Linguagens de Programação; DCC035 Pesquisa Operacional; MAT040 Equações Diferenciais C |
| 6 | DCCXXX Engenharia de Software; DCC605 Sistemas Operacionais; DCC053 Compiladores I |
| 7 | DCC636 Ética na Computação; DCCXXX Redes de Computadores; DCC641 Fundamentos de Sistemas Paralelos e Distribuídos; DCC642 Introdução à Inteligência Artificial |
| 8 | DCC637 Computação e Sociedade |
| 9 | DCC604 Projeto Orientado em Computação I |
| 10 | DCC009 Projeto Orientado em Computação II |

### 10. UFPE — Ciência da Computação (CIn)

- **Currículo/versão:** Grade para ingressantes a partir de 2024
- **Semestres (fluxo sugerido):** 9
- **Carga horária total:** 3.200 h (1.530 h obrigatórias, 780 h eletivas do perfil, 300 h livres, 270 h complementares, 320 h extensão)
- **Fonte oficial aberta:** https://portal.cin.ufpe.br/graduacao/ciencia-da-computacao/
- **Observação:** Página oficial do CIn; 7º e 8º períodos são só eletivas (ênfases).

| Semestre | Disciplinas obrigatórias (nome como na fonte) |
|---|---|
| 1 | CIN0132 Matemática Discreta; CIN0130 Sistemas Digitais; CIN0133 Introdução à Programação; CIN0131 Concepção de Artefatos Digitais |
| 2 | MA026 Cálculo Diferencial e Integral 1; CIN0135 Estruturas de Dados Orientadas a Objetos; CIN0134 Arquitetura de Computadores e Sistemas Operacionais; CIN0136 Desenvolvimento de Software |
| 3 | CIN0138 Álgebra Vetorial e Linear para Computação; CIN0140 Algoritmos; CIN0137 Banco de Dados; CIN0139 Integração e Evolução de Sistemas de Informação |
| 4 | CIN0142 Estatística e Probabilidade para Computação; CIN0141 Lógica para Computação; CIN0143 Introdução a Sistemas Distribuídos e Redes de Computadores; CIN0144 Aprendizado de Máquina e Ciência de Dados |
| 5 | CIN0148 Teoria da Computação; CIN0145 Programação Concorrente; CIN0146 Programação Funcional; CIN0147 Metodologia Científica; CIN0149 Informática e Sociedade |
| 6 | CIN0150 Compiladores |
| 9 | CIN0151 Trabalho de Conclusão de Curso |

## 4. Disciplinas canônicas (síntese das 10 grades)

Ordenadas por presença (quantas universidades têm a disciplina como obrigatória) e depois por semestre típico. ES = as 6 de Engenharia de Software; CC = as 4 de Ciência da Computação.

| # | Disciplina canônica | Área | Em quantas (de 10) | ES (de 6) | CC (de 4) | Semestre típico (mediana) | Mín | Máx | Mediana normalizada p/ 8 sem. |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Programação introdutória (Algoritmos e Programação I) | Programação | 10 | 6 | 4 | 1 | 1 | 1 | 1 |
| 2 | Matemática Discreta / Fundamentos Matemáticos da Computação | Matemática | 10 | 6 | 4 | 1 | 1 | 3 | 1 |
| 3 | Estruturas de Dados | Base | 10 | 6 | 4 | 2 | 2 | 4 | 2 |
| 4 | Arquitetura e Organização de Computadores | Base | 10 | 6 | 4 | 2 | 1 | 4 | 2 |
| 5 | Computação, Ética, Direito e Sociedade | Humanas/Gestão | 10 | 6 | 4 | 3,5 | 1 | 7 | 3,3 |
| 6 | Sistemas Operacionais | Sistemas/Infra | 10 | 6 | 4 | 4 | 2 | 6 | 4 |
| 7 | Introdução à Engenharia de Software / Engenharia de Software (geral) | Engenharia de Software | 9 | 5 | 4 | 1 | 1 | 6 | 1 |
| 8 | Probabilidade e Estatística | Matemática | 9 | 5 | 4 | 2,5 | 1 | 6 | 2,3 |
| 9 | Banco de Dados | Dados | 9 | 6 | 3 | 3 | 2 | 5 | 2,7 |
| 10 | Projeto e Análise de Algoritmos | Base | 9 | 5 | 4 | 4 | 3 | 6 | 3,8 |
| 11 | Redes de Computadores | Sistemas/Infra | 9 | 6 | 3 | 4,5 | 4 | 7 | 4,4 |
| 12 | Empreendedorismo, Economia e Gestão | Humanas/Gestão | 8 | 6 | 2 | 1 | 1 | 8 | 1 |
| 13 | Programação Orientada a Objetos | Programação | 8 | 6 | 2 | 3 | 2 | 3 | 2,6 |
| 14 | Linguagens e Paradigmas de Programação | Programação | 8 | 5 | 3 | 5 | 3 | 7 | 4,1 |
| 15 | Sistemas Distribuídos / Programação Concorrente e Paralela | Sistemas/Infra | 8 | 5 | 3 | 7 | 4 | 8 | 5,8 |
| 16 | TCC / Estágio / Extensão | Atividade integradora | 8 | 5 | 3 | 7,5 | 7 | 9 | 7 |
| 17 | Interação Humano-Computador | Engenharia de Software | 7 | 6 | 1 | 5 | 2 | 6 | 4,3 |
| 18 | Projeto integrador / Prática / Fábrica de Software | Engenharia de Software | 7 | 5 | 2 | 5 | 1 | 7 | 5 |
| 19 | Álgebra Linear / Geometria Analítica | Matemática | 6 | 2 | 4 | 1,5 | 1 | 3 | 1,4 |
| 20 | Programação II / Técnicas e laboratório de programação | Programação | 6 | 4 | 2 | 2 | 2 | 7 | 2 |
| 21 | Processos de Software / Métodos Ágeis | Engenharia de Software | 6 | 6 | 0 | 2 | 2 | 4 | 2 |
| 22 | Requisitos de Software | Engenharia de Software | 6 | 6 | 0 | 3 | 2 | 5 | 3 |
| 23 | Modelagem / Análise e Projeto (Design) de Software | Engenharia de Software | 6 | 6 | 0 | 3 | 2 | 6 | 3 |
| 24 | Arquitetura de Software | Engenharia de Software | 6 | 6 | 0 | 5 | 4 | 6 | 4,5 |
| 25 | Gerência de Configuração / Integração e Entrega Contínua | Engenharia de Software | 6 | 6 | 0 | 5 | 3 | 8 | 4,8 |
| 26 | Teste de Software / Verificação e Validação | Engenharia de Software | 6 | 6 | 0 | 6 | 4 | 7 | 5 |
| 27 | Qualidade de Software | Engenharia de Software | 6 | 6 | 0 | 6 | 4 | 7 | 6 |
| 28 | Manutenção e Evolução de Software | Engenharia de Software | 6 | 5 | 1 | 6 | 3 | 8 | 6 |
| 29 | Cálculo I | Matemática | 5 | 1 | 4 | 1 | 1 | 2 | 1 |
| 30 | Lógica para Computação | Base | 5 | 2 | 3 | 1,5 | 1 | 4 | 1,5 |
| 31 | Sistemas Digitais / Álgebra Booleana | Base | 5 | 1 | 4 | 2 | 1 | 4 | 1,8 |
| 32 | Gerência de Projetos de Software | Engenharia de Software | 5 | 5 | 0 | 4 | 3 | 8 | 4 |
| 33 | Metodologia Científica / Comunicação acadêmica | Humanas/Gestão | 5 | 3 | 2 | 5 | 1 | 7 | 4,5 |
| 34 | Desenvolvimento para Dispositivos Móveis | Programação | 5 | 5 | 0 | 5,5 | 5 | 7 | 5,5 |
| 35 | Inteligência Artificial / Aprendizado de Máquina | IA | 5 | 3 | 2 | 6 | 4 | 7 | 6 |
| 36 | Cálculo II e seguintes (várias variáveis, séries, EDO) | Matemática | 4 | 1 | 3 | 2 | 2 | 3 | 1,9 |
| 37 | Desenvolvimento Web (front-end/back-end) | Programação | 4 | 4 | 0 | 4 | 4 | 4 | 4 |
| 38 | Banco de Dados avançado / Persistência | Dados | 4 | 4 | 0 | 4,5 | 3 | 6 | 4,2 |
| 39 | Compiladores | Base | 4 | 1 | 3 | 6 | 5 | 8 | 5,1 |
| 40 | Introdução à Computação / Fundamentos de Computação | Base | 3 | 2 | 1 | 1 | 1 | 1 | 1 |
| 41 | Cálculo / Métodos Numéricos | Matemática | 3 | 1 | 2 | 3 | 3 | 6 | 3 |
| 42 | Outras matemáticas (matemática básica, álgebra, pesquisa operacional, modelagem) | Matemática | 3 | 1 | 2 | 3 | 1 | 4 | 3 |
| 43 | Engenharia de Software Experimental / Medição | Engenharia de Software | 3 | 3 | 0 | 5 | 5 | 8 | 5 |
| 44 | Segurança da Informação | Sistemas/Infra | 3 | 3 | 0 | 8 | 4 | 8 | 7,1 |
| 45 | Física (geral e experimental) | Matemática | 2 | 1 | 1 | 1,5 | 1 | 2 | 1,4 |
| 46 | Ciência de Dados | Dados | 2 | 0 | 2 | 4 | 4 | 4 | 3,5 |
| 47 | Teoria da Computação / Linguagens Formais | Base | 2 | 0 | 2 | 4,5 | 4 | 5 | 3,9 |
| 48 | Formação geral de engenharia (desenho, ambiente, introdução à engenharia) | Outros | 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 49 | Sistemas Embarcados | Sistemas/Infra | 1 | 1 | 0 | 7 | 7 | 7 | 5,7 |
## 5. Proposta de grade de referência em 8 semestres

A proposta segue a mediana normalizada da tabela acima, com ajustes por pré-requisito. Por exemplo, Estruturas de Dados vem antes de Algoritmos, e Sistemas Operacionais vem antes de Redes e de Distribuídos. O núcleo **BASE** reúne os fundamentos que sustentam o resto: como o computador funciona, bits/binário, lógica, arquitetura, algoritmos, estruturas de dados, matemática discreta, sistemas operacionais e redes. **Aplicadas** é o que se constrói em cima disso. Entre parênteses: em quantas das 10 universidades a disciplina é obrigatória.

| Sem. | BASE (fundamentos) | Matemática de apoio | Aplicadas (Programação, ES, Dados, IA, Gestão) |
|---|---|---|---|
| 1 | **Introdução à Computação** (como o computador funciona, bits, binário, representação de dados) (3; o conteúdo aparece dentro de outras disciplinas em quase todas) · **Lógica para Computação** (5) · **Sistemas Digitais / Álgebra Booleana** (5) | **Matemática Discreta** (10) | Programação introdutória (10) · Introdução à Engenharia de Software (9) |
| 2 | **Estruturas de Dados** (10) · **Arquitetura e Organização de Computadores** (10) | Probabilidade e Estatística (9) · Álgebra Linear (6) | Programação II / laboratório (6) · Processos de Software e Métodos Ágeis (6, todas as de ES) |
| 3 | — (consolidação: exercícios de ED e arquitetura, assembly básico) | Cálculo I (5; obrigatória em todas as de CC, mas só em 1 das 6 de ES) | Programação Orientada a Objetos (8) · Banco de Dados (9) · Requisitos de Software (6) · Modelagem/Projeto de Software (6) · Computação, Ética e Sociedade (10) |
| 4 | **Projeto e Análise de Algoritmos** (9) · **Sistemas Operacionais** (10) | — | Linguagens e Paradigmas de Programação (8) · Gerência de Projetos (5) · Desenvolvimento Web (4; todas as de ES "de mercado") |
| 5 | **Redes de Computadores** (9) | — | Arquitetura de Software (6) · Interação Humano-Computador (7) · Teste/V&V (6) · Gerência de Configuração, CI/CD (6) · Projeto integrador / Fábrica de Software (7) |
| 6 | **Sistemas Distribuídos / Concorrência** (8) | Métodos Numéricos (3, opcional) | Qualidade de Software (6) · Manutenção e Evolução (6) · Inteligência Artificial / ML (5) · Mobile (5) · Banco de Dados avançado (4) |
| 7 | Segurança da Informação (3; recomendada, apesar da baixa presença) · *Teoria da Computação e Compiladores (opcionais, típicas de CC)* | — | ES Experimental / Medição (3) · Metodologia Científica (5) · Empreendedorismo e Gestão (8) · TCC I / Estágio |
| 8 | — | — | TCC II / Estágio · optativas de ênfase (IA, dados, segurança, nuvem) |

**Leitura rápida para o painel:** o núcleo BASE tem 11 disciplinas: Introdução à Computação, Lógica, Sistemas Digitais, Matemática Discreta, Estruturas de Dados, Arquitetura, Algoritmos, Sistemas Operacionais, Redes, Distribuídos e Segurança. Destas, 6 são obrigatórias em 9 ou 10 das 10 universidades: Matemática Discreta, Estruturas de Dados, Arquitetura, Algoritmos, Sistemas Operacionais e Redes. Junto com Programação, são o "esqueleto" comum de qualquer curso de Computação no Brasil.

## 6. Observações: onde as universidades divergem e por quê

1. **Matemática contínua divide ES e CC.** Cálculo I é obrigatório nas 4 de CC e em só 1 das 6 de ES (a UnB, que está numa faculdade de engenharia). Física aparece só na UnB e na Unicamp. UFG, UFC Quixadá, UTFPR-DV, UFMS e UFCA ficam em Matemática Discreta, Estatística e, às vezes, Álgebra Linear. A razão: as ES seguem as Diretrizes Curriculares de Computação (2016), que permitem trocar Cálculo por matemática discreta e aplicada. A UnB-Gama segue o modelo de engenharia (Cálculo, Física, Desenho, Engenharia Econômica no ciclo básico) e por isso tem 10 semestres.
2. **As disciplinas de ES são exclusivas dos cursos de ES.** Requisitos, Modelagem, Arquitetura de Software, Teste, Qualidade, Gerência de Configuração e Processos aparecem nas 6 de ES e em **nenhuma** das 4 de CC. Lá existe uma única "Engenharia de Software" genérica: USP no 5º semestre, Unicamp no 5º, UFMG no 6º, UFPE no 2º ("Desenvolvimento de Software"). Nas ES, a área começa já no 1º ou 2º semestre.
3. **A USP é a mais flexível.** São só cerca de 20 obrigatórias concentradas nos 4 primeiros semestres (1.500 h de 3.525 h). Banco de Dados, Redes, Compiladores, IA e IHC **não são obrigatórias** no BCC-USP: o aluno monta a formação com cerca de 12 eletivas de computação. Por isso a USP "puxa para baixo" várias contagens.
4. **O que é universal.** Programação introdutória, Matemática Discreta, Estruturas de Dados, Arquitetura de Computadores, Sistemas Operacionais e Computação/Ética/Sociedade aparecem nas 10. Banco de Dados, Algoritmos e Redes aparecem em 9 (faltam Banco de Dados e Redes na USP e Projeto e Análise de Algoritmos na UTFPR-DV). Esse é o núcleo seguro do painel.
5. **Lógica e Sistemas Digitais dividem as escolas ao meio (5 de 10).** CC e UnB têm circuitos e lógica booleana. As ES "de software" começam direto em arquitetura (UFG, UFCA, UFMS, UTFPR). Para quem quer entender "como o computador funciona", vale manter bits, binário e portas lógicas no 1º semestre, mesmo que o curso EAD não tenha.
6. **A duração muda a mediana.** Os cursos de 9 ou 10 semestres (UnB, UFG, Unicamp noturno, UFMG, UFPE) empurram disciplinas para depois. Por isso a tabela traz também a mediana normalizada para 8 semestres, que é a usada na proposta.
7. **Temas novos ainda dividem.** IA ou Aprendizado de Máquina é obrigatória em 5 de 10 (UFMG, UFPE, UTFPR-DV, UFMS, UFCA). Ciência de Dados só em UFMG e UFPE. Desenvolvimento Web e Mobile são obrigatórios nas ES mais recentes (UFC Quixadá, UTFPR-DV, UFMS, UFCA) e ausentes nas CC. **Segurança da Informação é obrigatória em só 3** (UFG, UTFPR-DV, UFCA), uma lacuna, dado o mercado.
8. **Desenhos integrados.** A UFPE (grade 2024) junta conteúdos em disciplinas híbridas: "Arquitetura de Computadores e Sistemas Operacionais", "Estruturas de Dados Orientadas a Objetos", "Sistemas Distribuídos e Redes", "Aprendizado de Máquina e Ciência de Dados". A UFG junta "Sistemas Operacionais e Redes". Em grades enxutas, fundamentos de sistemas recebem menos horas.
9. **Projeto prático contínuo é marca das ES.** UFC Quixadá (Projeto Integrado I a III), UTFPR (Fábrica de Software 1 e 2), UFMS (Prática em Desenvolvimento I e II), UFG (Prática em ES, com 320 h de extensão) e UnB (Projeto Integrador 1 e 2) usam projetos com cliente real. Nas CC, o projeto fica no TCC ou em eletivas.
10. **Teoria da Computação e Compiladores são marca de CC.** Compiladores é obrigatório na UnB e em 3 de 4 CC. Teoria da Computação só na UFMG e na UFPE. Na proposta, ficam como opcionais do 7º semestre.

## 7. Limitações
- UnB e UTFPR-DV foram lidas por WebFetch, ou seja, por um resumidor automático. Os nomes batem com a estrutura do PPC, mas devem ser conferidos no PDF. O 8º período da UTFPR-DV está marcado "(conferir)".
- UFC Quixadá: as obrigatórias do 2º ao 6º semestre estão listadas, mas sem semestre (no CSV, `semestre = 2-6`).
- UFMS: o fluxograma não informa a carga horária total.
- A classificação em canônicas e áreas é minha: há casos de fronteira, como "Domínios de Software" (UFG) entrar em Projeto integrador. O CSV permite refazer a classificação.
