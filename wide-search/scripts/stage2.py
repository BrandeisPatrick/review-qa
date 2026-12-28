import json,re,glob,random
D={r['n']:r for r in json.load(open('all.json'))}
K={}
for f in sorted(glob.glob('kept/k*.txt')):
    for l in open(f):
        p=l.strip().split('|')
        if len(p)>=3 and p[0].isdigit() and int(p[0]) in D: K[int(p[0])]=(p[1],p[2][:1])
print('kept after titles',len(K),{x:sum(v[1]==x for v in K.values()) for x in '123'})
chk=[int(l.split('|')[0]) for l in open('titles_check.txt')]
sec={int(l.split('|')[0]) for l in open('check_second.txt') if l[0].isdigit()}
a=sum((n in K)==(n in sec) for n in chk); both=sum(n in K and n in sec for n in chk); N=len(chk); k1=sum(n in K for n in chk); k2=len(sec&set(chk))
po=a/N; pe=(k1*k2+(N-k1)*(N-k2))/N**2
print('second reader: n',N,'first kept',k1,'second kept',k2,'both',both,'agree',round(po,3),'kappa',round((po-pe)/(1-pe),3)); print('second kept, first dropped:',[D[n]['title'][:90] for n in sec if n not in K][:25])
ids=sorted(K); noabs=[n for n in ids if len(D[n]['abstract'])<80]; ids=[n for n in ids if n not in set(noabs)]
print('no abstract',len(noabs),'to abstract screen',len(ids)); json.dump(noabs,open('noabs.json','w'))
random.seed(7); random.shuffle(ids); P=10
for p in range(P):
    with open(f'abs_{p+1}.txt','w') as fh:
        for n in ids[p::P]:
            r=D[n]; ab=' '.join(re.sub(r'<[^>]+>','',r['abstract']).split())
            fh.write(f"{n}|{'+'.join(r['steps'])}|{r['date'][:4]}|{(r['venue'] or 'none')[:40]}|{' '.join(r['title'].split())}\n   {ab[:430]}{' ... '+ab[-230:] if len(ab)>700 else ab[430:]}\n")
    print(p+1,len(ids[p::P]),end='; ')
