import json,re,collections
d=json.load(open('/home/claude/catalogo/catalogo.json'))
N={x['n']:x for x in d}
OUT='/home/claude/catalogo/galaxia/'
# ---------- grade ----------
# (id, nome, area, base, presenca, prereqs, desc)
S={
1:[('introducao-a-computacao','Introdução à Computação','Base',1,3,[],'Como o computador funciona por dentro: bits, binário, hexadecimal, memória e a CPU.'),
 ('logica-para-computacao','Lógica para Computação','Base',1,5,[],'Lógica proposicional e de predicados, base para provar e raciocinar sobre programas.'),
 ('sistemas-digitais','Sistemas Digitais / Álgebra Booleana','Base',1,5,[],'Portas lógicas, circuitos combinacionais e sequenciais, memória e relógio.'),
 ('matematica-discreta','Matemática Discreta','Base',1,10,[],'Conjuntos, relações, contagem, grafos e indução: a matemática da computação.'),
 ('programacao-introdutoria','Programação Introdutória (Algoritmos e Programação I)','Programação',0,10,[],'Primeiros programas: variáveis, condições, laços, funções e depuração.'),
 ('introducao-a-engenharia-de-software','Introdução à Engenharia de Software','Engenharia de Software',0,9,[],'O que é construir software em equipe, ao longo do tempo, com qualidade.')],
2:[('estruturas-de-dados','Estruturas de Dados','Base',1,10,['programacao-introdutoria','matematica-discreta'],'Listas, pilhas, filas, árvores, tabelas hash e grafos, com custo de cada operação.'),
 ('arquitetura-de-computadores','Arquitetura e Organização de Computadores','Base',1,10,['introducao-a-computacao','sistemas-digitais'],'CPU, memória, barramentos, Assembly e como o hardware executa programas.'),
 ('probabilidade-e-estatistica','Probabilidade e Estatística','Matemática',0,9,['matematica-discreta'],'Probabilidade, distribuições e inferência para decidir com dados.'),
 ('algebra-linear','Álgebra Linear','Matemática',0,6,['matematica-discreta'],'Vetores, matrizes e transformações, base de gráficos e aprendizado de máquina.'),
 ('programacao-ii','Programação II / Laboratório de Programação','Programação',0,6,['programacao-introdutoria'],'Programas maiores: modularização, arquivos, testes simples e boas práticas.'),
 ('processos-de-software-e-metodos-ageis','Processos de Software e Métodos Ágeis','Engenharia de Software',0,6,['introducao-a-engenharia-de-software'],'Ciclos de desenvolvimento: cascata, Scrum, Kanban e agilidade.')],
3:[('calculo-i','Cálculo I','Matemática',0,5,['matematica-discreta'],'Limites, derivadas e integrais de uma variável.'),
 ('programacao-orientada-a-objetos','Programação Orientada a Objetos','Programação',0,8,['programacao-ii','estruturas-de-dados'],'Classes, herança, polimorfismo e padrões de projeto.'),
 ('banco-de-dados','Banco de Dados','Dados',0,9,['estruturas-de-dados','matematica-discreta'],'Modelo relacional, SQL, normalização e transações.'),
 ('requisitos-de-software','Requisitos de Software','Engenharia de Software',0,6,['processos-de-software-e-metodos-ageis'],'Descobrir, escrever e validar o que o software precisa fazer.'),
 ('modelagem-e-projeto-de-software','Modelagem e Projeto (Design) de Software','Engenharia de Software',0,6,['programacao-orientada-a-objetos','requisitos-de-software'],'Representar e desenhar o software antes e durante a construção.'),
 ('computacao-etica-e-sociedade','Computação, Ética, Direito e Sociedade','Humanas/Gestão',0,10,[],'Impacto social da tecnologia, ética profissional, licenças e leis como a LGPD.')],
4:[('projeto-e-analise-de-algoritmos','Projeto e Análise de Algoritmos','Base',1,9,['estruturas-de-dados','matematica-discreta'],'Como medir e comparar algoritmos: complexidade, recursão, divisão e conquista.'),
 ('sistemas-operacionais','Sistemas Operacionais','Base',1,10,['arquitetura-de-computadores','estruturas-de-dados'],'Processos, memória, arquivos e como o sistema divide a máquina entre programas.'),
 ('linguagens-e-paradigmas-de-programacao','Linguagens e Paradigmas de Programação','Programação',0,8,['programacao-orientada-a-objetos'],'Paradigmas (objetos, funcional, concorrente), tipagem e como linguagens são projetadas.'),
 ('gerencia-de-projetos-de-software','Gerência de Projetos de Software','Engenharia de Software',0,5,['processos-de-software-e-metodos-ageis','requisitos-de-software'],'Estimativa, prazos, equipes e acompanhamento de projetos.'),
 ('desenvolvimento-web','Desenvolvimento Web (front-end e back-end)','Programação',0,4,['banco-de-dados','programacao-orientada-a-objetos'],'Como uma aplicação web funciona do navegador ao servidor.')],
5:[('redes-de-computadores','Redes de Computadores','Base',1,9,['sistemas-operacionais'],'Camadas, TCP/IP, sockets, DNS e como os dados viajam pela internet.'),
 ('arquitetura-de-software','Arquitetura de Software','Engenharia de Software',0,6,['modelagem-e-projeto-de-software','desenvolvimento-web'],'Decisões estruturais: camadas, serviços, dados e trocas entre qualidades.'),
 ('interacao-humano-computador','Interação Humano-Computador','Engenharia de Software',0,7,['desenvolvimento-web'],'Projetar interfaces que as pessoas entendem e conseguem usar.'),
 ('teste-de-software','Teste de Software / Verificação e Validação','Engenharia de Software',0,6,['programacao-orientada-a-objetos','requisitos-de-software'],'Testes automatizados, TDD, cobertura e estratégia de verificação.'),
 ('gerencia-de-configuracao-e-cicd','Gerência de Configuração e Entrega Contínua (CI/CD)','Engenharia de Software',0,6,['sistemas-operacionais','teste-de-software'],'Controle de versão, integração contínua, deploy e infraestrutura como código.'),
 ('projeto-integrador','Projeto Integrador / Fábrica de Software','Engenharia de Software',0,7,['modelagem-e-projeto-de-software','teste-de-software'],'Construir um sistema real, em equipe, do requisito ao deploy.')],
6:[('sistemas-distribuidos-e-concorrencia','Sistemas Distribuídos e Concorrência','Base',1,8,['redes-de-computadores','sistemas-operacionais'],'Threads, paralelismo, consenso, escala e falhas em sistemas com várias máquinas.'),
 ('metodos-numericos','Métodos Numéricos','Matemática',0,3,['calculo-i','algebra-linear'],'Aproximar soluções por computador: erros, simulação e métodos iterativos.'),
 ('qualidade-de-software','Qualidade de Software','Engenharia de Software',0,6,['teste-de-software'],'Métricas, revisão de código, padrões e como medir se o software é bom.'),
 ('manutencao-e-evolucao-de-software','Manutenção e Evolução de Software','Engenharia de Software',0,6,['arquitetura-de-software'],'Sistemas legados, dívida técnica, refatoração e migrações.'),
 ('inteligencia-artificial-e-ml','Inteligência Artificial / Aprendizado de Máquina','IA',0,5,['probabilidade-e-estatistica','algebra-linear','projeto-e-analise-de-algoritmos'],'Redes neurais, modelos de linguagem (LLMs) e seus limites.'),
 ('desenvolvimento-mobile','Desenvolvimento para Dispositivos Móveis','Programação',0,5,['desenvolvimento-web','interacao-humano-computador'],'Aplicativos para celular: plataformas, ciclo de vida e publicação.'),
 ('banco-de-dados-avancado','Banco de Dados Avançado / Persistência','Dados',0,4,['banco-de-dados','sistemas-distribuidos-e-concorrencia'],'Índices, NoSQL, replicação, desempenho e escolha de armazenamento.')],
7:[('seguranca-da-informacao','Segurança da Informação','Base',1,3,['redes-de-computadores','sistemas-operacionais'],'Criptografia, autenticação, ameaças comuns e proteção de aplicações e sistemas.'),
 ('teoria-da-computacao-e-compiladores','Teoria da Computação e Compiladores (opcional)','Base',0,4,['projeto-e-analise-de-algoritmos','linguagens-e-paradigmas-de-programacao'],'O que é computável (Turing), linguagens formais e como compiladores traduzem código.'),
 ('engenharia-de-software-experimental-e-medicao','Engenharia de Software Experimental / Medição','Engenharia de Software',0,3,['qualidade-de-software','probabilidade-e-estatistica'],'Medir e comparar técnicas com método, números e cuidado com vieses.'),
 ('metodologia-cientifica','Metodologia Científica','Humanas/Gestão',0,5,['probabilidade-e-estatistica'],'Pensar e escrever com rigor: hipótese, evidência, argumentação e leitura crítica.'),
 ('empreendedorismo-e-gestao','Empreendedorismo, Economia e Gestão','Humanas/Gestão',0,8,['gerencia-de-projetos-de-software'],'Negócios de tecnologia, startups, mercado e gestão de pessoas e produtos.'),
 ('tcc-i-e-estagio','TCC I / Estágio','Atividade integradora',0,8,['projeto-integrador'],'Escolher e planejar o trabalho final ou estágio; carreira e primeiros passos no mercado.')],
8:[('tcc-ii-e-estagio','TCC II / Estágio','Atividade integradora',0,8,['tcc-i-e-estagio'],'Concluir, apresentar e comunicar o trabalho final.'),
 ('optativas-de-enfase','Optativas de Ênfase (IA, dados, segurança, nuvem)','Optativas',0,None,['inteligencia-artificial-e-ml','seguranca-da-informacao','banco-de-dados-avancado'],'Aprofundamento escolhido pelo estudante; aqui, IA aplicada e agentes de código.')],
}
nuc=[];sem=[];ids=set()
for s,l in S.items():
    ds=[]
    for i,n,a,b,p,pr,ds_ in l:
        ids.add(i)
        ds.append({'id':i,'nome':n,'area':a,'base':bool(b),'presenca_10_univ':p,'pre_requisitos':pr})
        if b: nuc.append({'id':i,'nome':n,'area':a,'presenca_10_univ':p,'descricao_curta':ds_})
    sem.append({'numero':s,'disciplinas':ds})
for s in sem:
    for x in s['disciplinas']:
        for p in x['pre_requisitos']: assert p in ids,p
assert len(nuc)==11
json.dump({'versao':'2026-11','nucleo_base':nuc,'semestres':sem},open(OUT+'grade-referencia.json','w'),ensure_ascii=False,indent=1)
sem_of={x['id']:s['numero'] for s in sem for x in s['disciplinas']}
# ---------- mapeamento ----------
M={
'introducao-a-computacao':[569,580,575,586,576,570,606,616,605,386,343],
'logica-para-computacao':[199,828],
'sistemas-digitais':[569,570,587],
'matematica-discreta':[554,555,475,839],
'programacao-introdutoria':[343,582,523,559,563,551,625,499,500,386],
'introducao-a-engenharia-de-software':[207,508,135,463,159,137,134,265,199,550],
'estruturas-de-dados':[583,584,66,441,443,605],
'arquitetura-de-computadores':[575,586,569,576,570,587,787,588,590,685],
'probabilidade-e-estatistica':[444,68,326,600,566,280,778],
'algebra-linear':[640],
'programacao-ii':[583,92,99,123,125,124,255,54,185,404,396],
'processos-de-software-e-metodos-ageis':[297,195,116,190,136,191,294,328,364,537,543,291,296,368],
'calculo-i':[],
'programacao-orientada-a-objetos':[596,45,10,37,51],
'banco-de-dados':[607,584,633,535,128],
'requisitos-de-software':[207,495,9,280,152],
'modelagem-e-projeto-de-software':[596,634,11,37,10,15,519],
'computacao-etica-e-sociedade':[573,560,420,77,341,491,836,789,794,786,632,669,799],
'projeto-e-analise-de-algoritmos':[584,66,441,443,99,605,629],
'sistemas-operacionais':[540,616,617,531,532,528,530,591,592,628,817,546,586],
'linguagens-e-paradigmas-de-programacao':[499,500,67,606,625,509,510,635,10,45,394,50,184,61,404],
'gerencia-de-projetos-de-software':[495,508,283,314,464,322,619,295,149,151,192,543,609],
'desenvolvimento-web':[524,525,526,613,11,602,622,599,706,421,69],
'redes-de-computadores':[610,611,612,613,614,615,794,675],
'arquitetura-de-software':[11,37,634,519,602,535,224,69,265,763,742],
'interacao-humano-computador':[524,706,573,347],
'teste-de-software':[42,356,226,619,407,409,709,335],
'gerencia-de-configuracao-e-cicd':[557,558,153,70,212,533,534,602,628,601,806,429,481],
'projeto-integrador':[398,407,409,702,711,715,698,712,719],
'sistemas-distribuidos-e-concorrencia':[528,530,599,622,93,475,633,707,89,405,333,401,402,350,395],
'metodos-numericos':[566],
'qualidade-de-software':[290,137,42,335,742,828,757],
'manutencao-e-evolucao-de-software':[265,135,40,463,715,281,721,288],
'inteligencia-artificial-e-ml':[640,638,669,656,737,810,816,664,663,732,820,665,629,573,632],
'desenvolvimento-mobile':[345,346],
'banco-de-dados-avancado':[535,633,639,391],
'seguranca-da-informacao':[554,555,637,334,577,614,344,361,676,679,681,689,716,774,837,792,597,620,360],
'teoria-da-computacao-e-compiladores':[575,576,606,582,527,499,500,828,553,775],
'engenharia-de-software-experimental-e-medicao':[134,778,335,99,800,838],
'metodologia-cientifica':[134,563,41,165,444,566,501,511,512,551,68],
'empreendedorismo-e-gestao':[538,539,594,280,327,337,330,9,536,521,196,150,621],
'tcc-i-e-estagio':[514,550,496,503,139,521,579,556,598,600],
'tcc-ii-e-estagio':[329,60,494,457,331,627],
'optativas-de-enfase':[737,816,664,719,696,702,736,742,804,749,750,763,796,689,716,774,695,688,793],
}
assert set(M)==ids,(ids^set(M))
cnt=collections.Counter(n for l in M.values() for n in l)
bad=[(n,c) for n,c in cnt.items() if c>3]
assert not bad,bad
# duplicates inside list
for k,l in M.items(): assert len(l)==len(set(l)),k
ANG={ # frase de relevância por disciplina
'introducao-a-computacao':'Mostra como o computador funciona por baixo',
'logica-para-computacao':'Aborda rigor lógico e prova de correção',
'sistemas-digitais':'Mostra o hardware digital na prática',
'matematica-discreta':'Usa matemática discreta na prática',
'programacao-introdutoria':'Ajuda quem está começando a programar',
'introducao-a-engenharia-de-software':'Explica por que fazer software é diferente de só programar',
'estruturas-de-dados':'Ensina estruturas de dados e seus custos',
'arquitetura-de-computadores':'Explica o funcionamento de CPU, memória e armazenamento',
'probabilidade-e-estatistica':'Trabalha raciocínio estatístico',
'algebra-linear':'Dá o contexto de matrizes e redes neurais',
'programacao-ii':'Boa prática de programação em projetos maiores',
'processos-de-software-e-metodos-ageis':'Discute processos e agilidade com visão crítica',
'calculo-i':'',
'programacao-orientada-a-objetos':'Discute orientação a objetos e padrões com senso crítico',
'banco-de-dados':'Explica bancos de dados e índices',
'requisitos-de-software':'Mostra como entender o que o cliente precisa',
'modelagem-e-projeto-de-software':'Trata de modelagem e projeto de software',
'computacao-etica-e-sociedade':'Discute impacto social, leis e ética em tecnologia',
'projeto-e-analise-de-algoritmos':'Compara algoritmos e seus custos',
'sistemas-operacionais':'Explica o que o sistema operacional faz por baixo',
'linguagens-e-paradigmas-de-programacao':'Compara linguagens e paradigmas',
'gerencia-de-projetos-de-software':'Trata de estimativa, prazo e gestão de equipes',
'desenvolvimento-web':'Explica como a web funciona de ponta a ponta',
'redes-de-computadores':'Explica como os dados viajam pela rede',
'arquitetura-de-software':'Discute decisões de arquitetura e suas trocas',
'interacao-humano-computador':'Toca em interface e experiência de uso',
'teste-de-software':'Trata de testes e qualidade',
'gerencia-de-configuracao-e-cicd':'Trata de versionamento, entrega e deploy',
'projeto-integrador':'Mostra um projeto real do início ao deploy',
'sistemas-distribuidos-e-concorrencia':'Trata de concorrência, escala e sistemas distribuídos',
'metodos-numericos':'Mostra modelagem e simulação com seus riscos',
'qualidade-de-software':'Discute qualidade, métricas e boas práticas',
'manutencao-e-evolucao-de-software':'Trata de legado, dívida técnica e evolução',
'inteligencia-artificial-e-ml':'Explica IA e LLMs, o que fazem e seus limites',
'desenvolvimento-mobile':'Apresenta desenvolvimento para celular',
'banco-de-dados-avancado':'Aprofunda escolha e desempenho de bancos',
'seguranca-da-informacao':'Trata de segurança e criptografia',
'teoria-da-computacao-e-compiladores':'Explica computabilidade e como linguagens são traduzidas',
'engenharia-de-software-experimental-e-medicao':'Mostra como medir e comparar com método',
'metodologia-cientifica':'Ajuda a pensar com método e evidência',
'empreendedorismo-e-gestao':'Discute negócios, startups e gestão',
'tcc-i-e-estagio':'Orienta carreira e primeiros passos no mercado',
'tcc-ii-e-estagio':'Ajuda a comunicar e apresentar o trabalho',
'optativas-de-enfase':'Aprofunda IA aplicada e agentes de código',
}
def sent(x):
    r=x['resumo'].strip()
    m=re.match(r'(.+?[.!?])(\s|$)',r); s=m.group(1) if m else r
    if len(s)>170: s=s[:170].rsplit(' ',1)[0]+'…'
    return s
AV={'Datado':'Datado: confira se ainda vale hoje antes de aplicar.','Superado':'Superado: há alternativa mais atual.','Obsoleto':'Obsoleto: só para contexto.','Histórico':'Histórico: valor de contexto, não de prática.','Pessoal':'Pessoal: opinião ou relato do autor.'}
def tipo(x,ref=False):
    if x['tipo']=='Vídeo Akitando (transcrição)' or (x['tipo']=='Post com vídeo' and x['akitando']):
        return 'leitura' if re.search(r'rant',x['titulo'],re.I) else 'aula'
    if x['tipo'].startswith('Vídeo'): return 'referencia'
    if re.search(r'Conversando com|Entrevista|Livros de Referência|LLM Benchmark|Chat with|Recomendação de Livros',x['titulo']): return 'referencia'
    return 'leitura'
def entry(n,ang):
    x=N[n]
    e={'n':n,'titulo':x['titulo'],'url':x['url'],'data':x['data'],'situacao':x['situacao'],'tipo':tipo(x)}
    if n==569: e['aula_pronta_url']='https://claude.ai/artifact/RtrptvcKCJ4jMVNftc415J'
    e['por_que']=(ang+': ' if ang else '')+sent(x) if ang else sent(x)
    if x['situacao'] in AV: e['aviso']=AV[x['situacao']]
    return e
res={k:[entry(n,ANG[k]) for n in l] for k,l in M.items()}
json.dump(res,open(OUT+'akita-por-disciplina.json','w'),ensure_ascii=False,indent=1)
# ---------- sem disciplina ----------
used=set(cnt)
DROP={23,32,34,278,515,604,513,520,644,231,788,564,286,387,456,194,186,227,300,363,492,358,111,117,24,518,517,254,370,180}
EXC={'omarchy','ai-jail','ai-memory','ai-usagebar','ghpending','frank','frankmd','frank-yomik','benchmarks-de-llm','modelos-locais','homelab','teclados','games','emulacao','retrocomputacao','midia-generativa','reviews','apple','blog','viagens','anime-e-manga','cinema-e-cultura-pop','bitcoin-e-criptomoedas','audio-e-video','hardware','armazenamento-e-backup','pessoal','politica','biografias','the-conf','theconf','off-topic'}
G=[('IA e agentes de código',{'llms','agentes-de-codigo','vibe-coding','inteligencia-artificial','machine-learning'}),
('Carreira e aprendizado',{'carreira','aprendizado','mercado-de-tecnologia','comunicacao','psicologia','startups','negocios','economia'}),
('Gestão e agilidade',{'agile','gestao'}),
('Engenharia de software e web',{'engenharia-de-software','arquitetura-de-software','testes','controle-de-versao','desenvolvimento-web','backend','frontend','performance','programacao','bancos-de-dados'}),
('Ferramentas e Linux',{'linux','ferramentas-de-desenvolvimento','containers','devops','cloud','automacao'}),
('Ruby, Rails e Elixir',{'ruby','rails','elixir-e-erlang','crystal','rust','linguagens-de-programacao','tutoriais'}),
('Segurança, leis e privacidade',{'seguranca','leis-regulacao','leis-e-regulacao'}),
('Ciência, filosofia e ideias',{'ciencia','filosofia','ciencia-da-computacao','algoritmos-e-estruturas-de-dados','sistemas-distribuidos','historia-da-computacao','redes'})]
out={g:[] for g,_ in G}
for x in d:
    n=x['n']
    if n in used or n in DROP or x['area'] in('Pessoal e Off-topic','Eventos e Comunidade'): continue
    if x['tipo'].startswith('Vídeo sem'): continue
    s=x['situacao']; tags=set(x['tags'])
    ak=tipo(x)=='aula'
    if s=='Atemporal' or (s=='Atual' and not tags&EXC) or (s=='Datado' and ak):
        if tags&EXC and s!='Atemporal': continue
        if tags&{'omarchy','ai-jail','ai-memory','ai-usagebar','ghpending','frank','frankmd','frank-yomik','benchmarks-de-llm','modelos-locais','homelab','teclados','games','emulacao','midia-generativa','reviews','apple','anime-e-manga','cinema-e-cultura-pop','bitcoin-e-criptomoedas','audio-e-video','politica','viagens','blog'} and not ak: continue
        if re.search(r'Entrevista|Conversando com|Off-Topic\] (Viagem)',x['titulo']) and False: continue
        for g,ts in G:
            if tags&ts:
                e={'n':n,'titulo':x['titulo'],'url':x['url'],'data':x['data'],'situacao':s,'tipo':tipo(x),'por_que':sent(x)}
                if s in AV: e['aviso']=AV[s]
                out[g].append(e);break
        else: out.setdefault('Outros temas',[]).append({'n':n,'titulo':x['titulo'],'url':x['url'],'data':x['data'],'situacao':s,'tipo':tipo(x),'por_que':sent(x)})
rank={'Atemporal':0,'Atual':1,'Datado':2}
for g in out: out[g].sort(key=lambda e:(rank[e['situacao']],e['data']))
out={g:l for g,l in out.items() if l}
json.dump(out,open(OUT+'posts-sem-disciplina.json','w'),ensure_ascii=False,indent=1)
# stats
tot=len(M);ligados=len(used)
print('disc',tot,'posts ligados',ligados,'ligacoes',sum(map(len,M.values())))
print({g:len(l) for g,l in out.items()},sum(map(len,out.values())))
bys=collections.defaultdict(lambda:[0,0])
for k,l in M.items():
    s=sem_of[k];bys[s][0]+=1;bys[s][1]+= 1 if l else 0
print(dict(bys));print('vazias',[k for k,l in M.items() if not l])
print(collections.Counter(e['tipo'] for l in res.values() for e in l))
