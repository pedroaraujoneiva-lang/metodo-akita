import json, re, sys, collections
p = json.load(open(sys.argv[1], encoding="utf-8"))
AREAS = [
 ("IA e LLMs", "inteligencia-artificial llms agentes-de-codigo vibe-coding benchmarks-de-llm modelos-locais midia-generativa machine-learning ai-memory ai-jail ai-usagebar frank frankmd frank-yomik ghpending the-m-akita-chronicles"),
 ("Fundamentos de Computação", "ciencia-da-computacao algoritmos-e-estruturas-de-dados redes historia-da-computacao sistemas-distribuidos computacao-quantica"),
 ("Engenharia de Software", "engenharia-de-software arquitetura-de-software testes agile programacao controle-de-versao performance seguranca"),
 ("Linguagens (Ruby, Rails, Elixir...)", "rails ruby elixir-e-erlang javascript rust java crystal zig linguagens-de-programacao"),
 ("Web, Infra e DevOps", "desenvolvimento-web backend frontend devops containers cloud bancos-de-dados mobile automacao"),
 ("Linux, Hardware e Ferramentas", "linux hardware omarchy homelab armazenamento-e-backup ferramentas-de-desenvolvimento open-source apple microsoft teclados retrocomputacao emulacao audio-e-video reviews produtividade"),
 ("Carreira, Aprendizado e Mercado", "carreira aprendizado gestao comunicacao negocios startups mercado-de-tecnologia economia entrevistas"),
 ("Eventos e Comunidade", "railssummit2008 railssummit2009 railssummit2010 rubyconfbr2010 rubyconfbr2011 rubyconfbr2012 rubyconfbr2013 rubyconfbr2014 rubyconfbr2015 railsconf2008 railsconf2009 railsconf2010 qcon2008 theconf rubykaigi2011 blog"),
 ("Pessoal e Off-topic", "filosofia psicologia politica ciencia games viagens cinema-e-cultura-pop anime-e-manga biografias bitcoin-e-criptomoedas leis-e-regulacao pessoal off-topic tutoriais"),
]
AREA_OF = {}
for i,(a,ts) in enumerate(AREAS):
    for t in ts.split(): AREA_OF.setdefault(t,(i,a))
EVENT = set(AREAS[7][1].split()) - {"blog"}
OBSOLETO = re.compile(r"\brails\s*[123](\.\d+)*\b|ruby\s*1\.[89]|\bmerb\b|\brjs\b|script\.?aculo|prototype\.js|\bmongrel\b|mephisto|rubinius|ironruby|macruby|jruby\s*1\.|passenger\s*[23]\b|capistrano\s*2|snow leopard|mac os x\s*10\.[4-8]|\bleopard\b|windows\s*(xp|vista)|\bflash\b|silverlight|heroku\s*(bamboo|aspen)|objective-c|ubuntu\s*(8|9|10|11|12|14|16)\.|vagrant|iphone\s*(3g|4)\b|google wave|orkut|ruby enterprise edition|rspec\s*1\b|coffee\s?script|backbone|angularjs|\bbower\b|boot2docker|docker machine|\bgrunt\b|textmate|netbeans|\bsvn\b|subversion|internet explorer\s*[5-9]\b|\bie\s*[6-8]\b|mysql\s*[45]\.[01]|postgres(ql)?\s*[89]\.|rails\s*summit|\bopenid\b|\bgemcutter\b|github\s*oficialmente", re.I)
ATEMPORAL = set("ciencia-da-computacao algoritmos-e-estruturas-de-dados redes historia-da-computacao sistemas-distribuidos engenharia-de-software arquitetura-de-software testes agile carreira aprendizado filosofia psicologia comunicacao gestao programacao linguagens-de-programacao biografias seguranca performance".split())
CONTEXTO = set("mercado-de-tecnologia startups economia politica leis-e-regulacao bitcoin-e-criptomoedas negocios microsoft apple".split())
PESSOAL = set("pessoal viagens cinema-e-cultura-pop games anime-e-manga reviews teclados".split())
FERRAMENTA = set("rails ruby javascript frontend devops containers cloud bancos-de-dados mobile linux hardware ferramentas-de-desenvolvimento tutoriais omarchy homelab armazenamento-e-backup elixir-e-erlang automacao audio-e-video emulacao controle-de-versao desenvolvimento-web backend java crystal rust zig".split())
IA = set(AREAS[0][1].split())
def area(tags):
    best = min((AREA_OF[t] for t in tags if t in AREA_OF), default=(9,"Pessoal e Off-topic"))
    return best[1]
def status(x):
    tags=set(x["tags"]); txt=x["titulo"]+" "+x["resumo"]; d=x["data"]
    if tags & EVENT or re.search(r"inscri[çc][õo]es|palestrante|encerramento|[úu]ltimos dias|falta[m]? s[óo]", x["titulo"], re.I):
        return "Histórico","Cobertura de evento ou aviso da época"
    m = OBSOLETO.search(x["titulo"])
    if re.search(r"oficialmente lan[çc]ado|lan[çc]ado!|released", x["titulo"], re.I) and d < "2020": return "Histórico","Notícia de lançamento da época"
    if m and d < "2025" and not x["akitando"]: return "Obsoleto", f"Cita tecnologia/versão fora de uso: {m.group(0)}"
    if "benchmarks-de-llm" in tags and d < "2026-09":
        return "Superado","Benchmark de modelos já substituído por testes mais novos"
    if tags & IA and d < "2025": return "Datado","IA muda muito rápido; ideias gerais valem, detalhes não"
    if d >= "2025": return "Atual","Publicado em 2025 ou 2026"
    if tags & PESSOAL and not (tags & ATEMPORAL): return "Pessoal","Relato pessoal ou entretenimento; não envelhece como técnica"
    if tags & CONTEXTO and not (tags & (ATEMPORAL - {"gestao"})): return "Datado","Análise de mercado/notícia ligada ao contexto da época"
    if re.search(r"retrospectiva|previs[õo]es|not[íi]cia", x["titulo"], re.I): return "Datado","Retrospectiva/previsão da época"
    if tags & ATEMPORAL and (x["akitando"] or not (tags & FERRAMENTA)):
        return "Atemporal","Fundamento, princípio ou carreira; continua valendo"
    if tags & FERRAMENTA:
        if d >= "2021": return "Datado","Ferramenta/versão recente, mas confira a versão atual"
        return "Datado","Ideia pode valer; comandos e versões provavelmente mudaram"
    if tags & ATEMPORAL: return "Atemporal","Princípio geral"
    return "Datado","Contexto da época"
for x in p:
    x["area"]=area(x["tags"]); x["situacao"],x["motivo"]=status(x)
    x["tipo"]="Vídeo Akitando (transcrição)" if x["akitando"] else ("Post com vídeo" if x["youtube"] else "Post")
json.dump(p, open(sys.argv[2],"w",encoding="utf-8"), ensure_ascii=False, indent=1)
print(collections.Counter(x["situacao"] for x in p))
print(collections.Counter(x["area"] for x in p))
c=collections.Counter((x["area"],x["situacao"]) for x in p)
for k,v in sorted(c.items()): print(k,v)
