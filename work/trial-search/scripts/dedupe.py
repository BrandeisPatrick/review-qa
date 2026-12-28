"""Merge the raw records of one string version; dedupe by DOI, arXiv id, then normalised title (union-find)."""
import json,re,glob,sys,os,collections,unicodedata
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import match
v=sys.argv[1]; R=[]; raw=collections.Counter(); 
nt=lambda s: re.sub(r'[^\w]','',re.sub(r'<[^>]+>','',unicodedata.normalize('NFKD',s or '').lower()))
def arx(r):
    for s in (r['id'] if r['src']=='arxiv' else '',r.get('doi') or '',r.get('url') or ''):
        m=re.search(r'(?:arxiv[./:]|abs/|pdf/|^)(\d{4}\.\d{4,5})',s.lower())
        if m: return m.group(1)
crm=collections.Counter()
for src in ('arxiv','openalex','crossref','acl'):
    for k in 'FU':
        f=f'{src}_{v}_{k}.jsonl' if src!='crossref' else f'crossref_{k}.jsonl'
        if not os.path.exists(f): continue
        seen=set()
        for l in open(f):
            r=json.loads(l)
            if r['id'] in seen: continue
            seen.add(r['id'])
            if src=='crossref':
                crm['fetched '+k]+=1
                if not match.match(v,k,r['title'],r['abstract']): continue
                crm['matched '+k]+=1
            if not ('2023'<=str(r['date'])[:4]<='2026'): crm['out of years '+src]+=1; continue
            r['kind']=k; raw[src,k]+=1; R.append(r)
par=list(range(len(R)))
def fd(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
key={}
for i,r in enumerate(R):
    ks=[]
    if r.get('doi'): ks.append('d:'+r['doi'].lower().replace('https://doi.org/','').strip())
    a=arx(r); 
    if a: ks.append('a:'+a)
    t=nt(r['title'])
    if len(t)>=20: ks.append('t:'+t)
    for q in ks:
        if q in key: par[fd(i)]=fd(key[q])
        else: key[q]=i
G=collections.defaultdict(list)
for i in range(len(R)): G[fd(i)].append(R[i])
out=[]; AUTO={'dataset','software','peer-review','supplementary-materials','erratum','paratext','component','retraction','study-registration','data-paper','software-paper','standard','reference-entry','book-review','letter'}
for g in G.values():
    g.sort(key=lambda r:(-len(r.get('abstract') or ''),r['src'],r['id']))
    ty=sorted({(r.get('type') or '').split('/')[-1] for r in g if r.get('type')})
    b=g[0]; out.append(dict(rid=min(r['id'] for r in g),title=b['title'],abstract=b.get('abstract') or '',date=min(str(r['date']) for r in g),srcs=sorted({r['src'] for r in g}),kinds=sorted({r['kind'] for r in g}),types=ty,
        venue=next((r.get('venue') for r in g if r.get('venue')),None),dois=sorted({r['doi'].lower().replace('https://doi.org/','') for r in g if r.get('doi')}),arxiv=next((arx(r) for r in g if arx(r)),None),field=next((r.get('field') for r in g if r.get('field')),None),
        auto_out=bool(ty) and all(t in AUTO for t in ty) and not any(r['src'] in('arxiv','acl') for r in g)))
out.sort(key=lambda r:r['rid']); json.dump(out,open(f'../dedup_{v}.json','w'),indent=0)
print('raw per source/kind',dict(raw)); print('crossref local match',dict(crm)); print('raw total',len(R),'after dedupe',len(out),'auto-removed by type',sum(r['auto_out'] for r in out),'to screen',sum(not r['auto_out'] for r in out))
S=[r for r in out if not r['auto_out']]
print('per year',sorted(collections.Counter(r['date'][:4] for r in S).items())); print('kinds',collections.Counter('+'.join(r['kinds']) for r in S))
print('source sets',collections.Counter('+'.join(r['srcs']) for r in S).most_common()); print('any source',{s:sum(s in r['srcs'] for r in S) for s in('arxiv','openalex','crossref','acl')}); print('only source',{s:sum(r['srcs']==[s] for r in S) for s in('arxiv','openalex','crossref','acl')})
print('no abstract',sum(len(r['abstract'])<40 for r in S)); print('by year x source',{s:sorted(collections.Counter(r['date'][:4] for r in S if s in r['srcs']).items()) for s in('arxiv','openalex','crossref','acl')})
