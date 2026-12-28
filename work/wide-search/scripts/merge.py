import json,re,glob,collections,unicodedata
nt=lambda s: re.sub(r'[^\w]','',re.sub(r'<[^>]+>','',unicodedata.normalize('NFKD',s or '').lower()))
def arx(r):
    for s in (r['id'] if r['src']=='arxiv' else '',r.get('doi') or '',r.get('url') or ''):
        m=re.search(r'(?:arxiv[./:]|abs/|pdf/|^)(\d{4}\.\d{4,5})',s.lower())
        if m: return m.group(1)
R=[]
for f in sorted(glob.glob('oa_S?.jsonl')+glob.glob('ax_S?.jsonl')):
    st=f[3:5]
    for l in open(f):
        r=json.loads(l); r['step']=st; R.append(r)
raw=len(R)
step1=[]
for r in json.load(open('../trial/dedup_V3.json')):
    if r['auto_out'] or r['date'][:4]=='2023': continue
    R.append(dict(src='step1',id=r['rid'],doi=(r['dois'] or [None])[0],title=r['title'],abstract=r['abstract'],date=r['date'],type=(r['types'] or [''])[0],url='https://arxiv.org/abs/'+r['arxiv'] if r['arxiv'] else None,venue=r['venue'],step='S1',lang=None)); 
par=list(range(len(R)))
def fd(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
key={}
for i,r in enumerate(R):
    ks=[]
    if r.get('doi'): ks.append('d:'+r['doi'].lower().replace('https://doi.org/','').strip())
    a=arx(r)
    if a: ks.append('a:'+a)
    t=nt(r['title'])
    if len(t)>=20: ks.append('t:'+t)
    for q in ks:
        if q in key: par[fd(i)]=fd(key[q])
        else: key[q]=i
G=collections.defaultdict(list)
for i in range(len(R)): G[fd(i)].append(R[i])
AUTO={'dataset','software','peer-review','supplementary-materials','erratum','paratext','component','retraction','study-registration','data-paper','software-paper','standard','reference-entry','book-review','letter','other'}
out=[]
for g in G.values():
    g.sort(key=lambda r:-len(r.get('abstract') or '')); b=g[0]
    ty=sorted({(r.get('type') or '').split('/')[-1] for r in g if r.get('type')})
    out.append(dict(title=b['title'],abstract=b.get('abstract') or '',date=min(str(r['date']) for r in g),steps=sorted({r['step'] for r in g}),types=ty,venue=next((r.get('venue') for r in g if r.get('venue')),None),doi=next((r['doi'] for r in g if r.get('doi')),None),arxiv=next((arx(r) for r in g if arx(r)),None),src=sorted({r['src'] for r in g}),
       auto=bool(ty) and all(t in AUTO for t in ty) and 'arxiv' not in {r['src'] for r in g}))
out.sort(key=lambda r:(r['date'],r['title'])); 
for i,r in enumerate(out): r['n']=i
json.dump(out,open('all.json','w'))
print('raw new',raw,'all with step1',len(R),'unique',len(out),'auto out',sum(r['auto'] for r in out))
K=[r for r in out if not r['auto']]
print('left',len(K),collections.Counter('+'.join(r['steps']) for r in K).most_common(15)); print(collections.Counter(r['date'][:4] for r in K)); print(collections.Counter((r['venue'] or '')[:40] for r in K).most_common(25)); print('arxiv id',sum(bool(r['arxiv']) for r in K),'noabs',sum(len(r['abstract'])<40 for r in K))
