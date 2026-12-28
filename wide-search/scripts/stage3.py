import json,glob,re,collections,csv
D={r['n']:r for r in json.load(open('all.json'))}
K={};out=collections.Counter()
for f in sorted(glob.glob('k2/a*.txt')):
    for l in open(f):
        p=[x.strip() for x in l.strip().split('|')]
        if not p[0].isdigit(): continue
        if p[1]=='K': K[int(p[0])]=dict(step=p[2],type=p[3] if len(p)>3 else '',read=p[4][:1] if len(p)>4 else '3')
        else: out[p[1][:1]]+=1
json.dump(K,open('kept_final.json','w'))
print('kept',len(K),'left out',dict(out)); 
st=collections.Counter(); 
for v in K.values():
    for s in set(re.findall(r'S[1-7]',v['step'])): st[s]+=1
print('per step',sorted(st.items())); print('type',collections.Counter(v['type'].split('/')[0] for v in K.values()).most_common(12)); print('read',collections.Counter(v['read'] for v in K.values()))
print('years',sorted(collections.Counter(D[n]['date'][:4] for n in K).items()))
done={}
for f in glob.glob('../notes3/ledger_*.csv'):
    for r in csv.reader(open(f)):
        m=re.search(r'\d{4}\.\d{4,5}',r[0]) if r else None
        if m: done[m.group(0)]=' '.join(r[5:6]) if len(r)>5 else ''
M=[n for n in K if K[n]['read']=='1']
for n in sorted(M,key=lambda n:(K[n]['step'],D[n]['date'])):
    r=D[n]; print(n,r['arxiv'] or (r['doi'] or '')[16:46],r['date'][:7],K[n]['step'],K[n]['type'],'['+done.get(r['arxiv'],'')+']',' '.join(r['title'].split())[:115])
