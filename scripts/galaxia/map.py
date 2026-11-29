import json,os,re,unicodedata,difflib,collections
d=json.load(open('catalogo.json'))
fs=sorted(os.listdir('llm/conhecimento/posts'))
def norm(s):
    s=unicodedata.normalize('NFKD',s.lower());s=''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]+',' ',s).strip()
idx=[]
for l in open('llm/conhecimento/INDICE.md',encoding='utf8'):
    m=re.match(r'\| (\d{4}-\d\d-\d\d) \| \[(.*)\]\((posts/[^)]+)\) \|',l)
    if m: idx.append(m.groups())
print(len(idx))
bydate=collections.defaultdict(list)
for dt,t,p in idx: bydate[dt].append((t,p))
used=set();res={};un=[]
for x in d:
    f='posts/'+x['data']+'-'+x['slug']+'.md'
    if f[6:] in fs: res[x['n']]=f;used.add(f);continue
    c=[(difflib.SequenceMatcher(None,norm(x['titulo']),norm(t)).ratio(),p) for t,p in bydate.get(x['data'],[]) if p not in used]
    c.sort(reverse=True)
    if c and c[0][0]>0.6: res[x['n']]=c[0][1];used.add(c[0][1])
    else: un.append((x['n'],x['data'],x['titulo'],x['tipo']))
print(len(res),len(un));print(un[:10])
print(collections.Counter(u[3] for u in un))
json.dump(res,open('scripts_g/cartao.json','w'))
