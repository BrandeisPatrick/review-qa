import json,re
D=json.load(open('all.json')); K=[r for r in D if not r['auto']]
dep=lambda r: re.search(r'zenodo|figshare|osf|preprints\.org|research square|techrxiv|authorea|underline|engrxiv',(r['venue'] or '')+' '+(r['doi'] or ''),re.I) and not r['arxiv']
dropdep=[r for r in K if dep(r)]; K=[r for r in K if not dep(r)]
nonlat=[r for r in K if len(re.findall(r'[^\x00-\u024f]',r['title']))>5]; K=[r for r in K if r not in nonlat]
print('dropped deposits',len(dropdep),'non-latin titles',len(nonlat),'to title screen',len(K))
json.dump([r['n'] for r in K],open('titlescreen_ids.json','w'))
import random; random.seed(20261228); random.shuffle(K)
P=8; 
for p in range(P):
    ch=K[p::P]
    open(f'titles_{p+1}.txt','w').write('\n'.join(f"{r['n']}|{r['date'][:4]}|{' '.join(r['title'].split())[:170]}" for r in ch))
    print(p+1,len(ch))
