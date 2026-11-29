import json, sys
p = json.load(open(sys.argv[1], encoding="utf-8"))
extra = [
 ("2018-08-12","mp7fOAmJBr0","From AkitaOnRails to Akitando (título traduzido pelo YouTube)","Vídeo de abertura do canal: a passagem do AkitaOnRails para o Akitando.","Pessoal e Off-topic","Histórico","Vídeo de apresentação do canal (2018)",["akitando","pessoal"]),
 ("2020-05-08","JVJHaefHPZ0","Chat with Fernando Ulrich | Understanding Economics (título traduzido pelo YouTube)","Conversa com o economista Fernando Ulrich sobre economia.","Carreira, Aprendizado e Mercado","Datado","Conversa sobre economia ligada ao contexto de 2020",["akitando","economia","entrevistas"]),
 ("2021-08-20","q0Q3GUjo9rg","Live: Aprendendo Novas Línguas com Matt vs Japan","Live sobre como aprender idiomas, com Matt vs Japan.","Carreira, Aprendizado e Mercado","Atemporal","Método de aprendizado; continua valendo",["akitando","aprendizado"]),
 ("2023-06-29","TYK940QeBKI","IAs são perigosas?","Live discutindo riscos e limites das IAs.","IA e LLMs","Datado","IA muda muito rápido; ideias gerais valem, detalhes não",["akitando","inteligencia-artificial"]),
 ("2024-03-15","UDrDg6uUOVs","Entendendo o Básico de IA e Redes Neurais - IAs vão te substituir??","Live explicando o básico de IA e redes neurais.","IA e LLMs","Datado","Base de redes neurais vale; panorama de ferramentas mudou",["akitando","inteligencia-artificial","machine-learning"]),
]
for d,yt,t,r,a,s,m,tags in extra:
    p.append(dict(data=d,titulo=t,slug="",url=f"https://www.youtube.com/watch?v={yt}",url_en="",resumo=r+" (resumo curto: sem transcrição no blog)",tags=tags,akitando=None,youtube=yt,palavras=0,blocos_codigo=0,draft=False,area=a,situacao=s,motivo=m,tipo="Vídeo sem transcrição no blog"))
p.sort(key=lambda x:x["data"])
for i,x in enumerate(p,1): x["n"]=i
json.dump(p, open(sys.argv[1],"w",encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(p))
