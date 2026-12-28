import json,re,glob,sys,os,xml.etree.ElementTree as ET
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import match
v=sys.argv[1]; ns={'a':'http://www.w3.org/2005/Atom'}
nt=lambda s: re.sub(r'[^a-z0-9]','',s.lower())
kn=[(e.find('a:id',ns).text.split('/abs/')[-1].split('v')[0],' '.join(e.find('a:title',ns).text.split()),' '.join(e.find('a:summary',ns).text.split())) for e in ET.parse('known_arxiv.xml').getroot().findall('a:entry',ns)]
o=json.load(open('known_openalex.json')); 
sa=json.load(open('known_simuser_openalex.json')); w={}
for k,ps in (sa.get('abstract_inverted_index') or {}).items():
    for p in ps: w[p]=k
kn.append(('10.1145/3613904.3642481',sa['title'],' '.join(w[i] for i in sorted(w))))
hits={}
for f in glob.glob(f'*_{v}_[FU].jsonl')+(glob.glob('crossref_[FU].jsonl')):
    src=os.path.basename(f).split('_')[0]; k=f[-7]
    for l in open(f):
        r=json.loads(l)
        if src=='crossref' and not match.match(v,k,r['title'],r['abstract']): continue
        for key in {nt(r['title'])[:60], (r.get('doi') or '').lower().replace('https://doi.org/',''), r['id'].split('v')[0] if src=='arxiv' else ''}:
            if key: hits.setdefault(key,set()).add(src+k)
tot=0
for i,t,a in kn:
    h=set()
    for key in (nt(t)[:60],i,'10.48550/arxiv.'+i): h|=hits.get(key,set())
    lf=match.match(v,'F',t,a,True); lu=match.match(v,'U',t,a,True)
    tot+=bool(h); print(('FOUND ' if h else 'MISSED'),i,t[:55],sorted(h),'| local F',lf,'U',lu)
print(v,'retrieved',tot,'of',len(kn))
