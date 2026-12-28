import gzip,re,json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import match
raw,v,outp=sys.argv[1:4]
txt=gzip.open(raw,'rt',encoding='utf-8').read()
ents=re.split(r'\n(?=@\w+\{)',txt); n=0; hits={'F':0,'U':0}; yrs={}
fo={k:open(f'{outp}_{v}_{k}.jsonl','w') for k in 'FU'}
def fld(e,f):
    m=re.search(r'\n\s*'+f+r'\s*=\s*(?:"(.*?)"|\{(.*?)\}|(\w+))\s*,?\n(?=\s*\w+\s*=|\})',e,re.S); return re.sub(r'\s+',' ',(m.group(1) or m.group(2) or m.group(3) or '')).replace('{','').replace('}','') if m else ''
for e in ents:
    y=fld(e,'year')
    if not y.isdigit() or not 2023<=int(y)<=2026: continue
    n+=1; yrs[y]=yrs.get(y,0)+1; t,a=fld(e,'title'),fld(e,'abstract')
    for k in 'FU':
        if match.match(v,k,t,a):
            hits[k]+=1; fo[k].write(json.dumps(dict(src='acl',id=fld(e,'url'),doi=('https://doi.org/'+fld(e,'doi').lower()) if fld(e,'doi') else None,title=t,abstract=a,date=y,type='acl'))+'\n')
print('entries',len(ents),'2023-26',n,yrs,'hits',hits)
