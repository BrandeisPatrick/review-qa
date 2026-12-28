import sys,time,urllib.parse,urllib.request,json,re,html,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
UA="literature-search-script/1.0"  # generic client name; the runs of 28 Dec 2026 wrongly sent a browser name
Q=dict(F=["GUI testing large language model agent","mobile app testing LLM bug detection","web application testing autonomous agent LLM","exploratory testing multimodal agent defects user interface","test automation generative AI user interface"],
       U=["usability evaluation large language model user interface","heuristic evaluation LLM usability issues","simulated users LLM agents usability testing","synthetic participants user experience testing GPT","accessibility issues detection LLM mobile app","dark patterns detection large language model user interface"])
def get(u):
    for t in range(2):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=45))
        except Exception as e: print('err',e,flush=True); time.sleep(12)
kind,out,rows=sys.argv[1],sys.argv[2],int(sys.argv[3])
only=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else None
for i,q in enumerate(Q[kind]):
    if only is not None and i not in only: continue
    u="https://api.crossref.org/works?"+urllib.parse.urlencode({'query.bibliographic':q,'filter':'from-pub-date:2023-01-01,until-pub-date:2026-12-31,type:journal-article,type:proceedings-article,type:posted-content','rows':rows,'select':'DOI,title,abstract,issued,type,container-title,publisher'})
    t=time.time(); j=get(u)
    if not j: print(kind,i,'FAILED'); continue
    its=j['message']['items']
    with open(out+'.jsonl','a') as fh:
        for r,x in enumerate(its):
            fh.write(json.dumps(dict(src='crossref',q=i,rank=r,id=x['DOI'],doi='https://doi.org/'+x['DOI'].lower(),title=html.unescape(re.sub(r'<[^>]+>','',' '.join(x.get('title') or []))),abstract=html.unescape(re.sub(r'<[^>]+>',' ',x.get('abstract') or '')).strip(),date='-'.join(str(p) for p in (x.get('issued',{}).get('date-parts') or [['']])[0]),type=x.get('type'),venue=(x.get('container-title') or [None])[0],publisher=x.get('publisher')))+'\n')
    print(kind,i,q,'total',j['message']['total-results'],'took',len(its),f'{time.time()-t:.1f}s',flush=True); time.sleep(3)
