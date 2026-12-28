import json,re,sys,os,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import match
nt=lambda s: re.sub(r'[^\w]','',(s or '').lower())[:60]
H=json.load(open('../holdout_relevant.json'))
for v in sys.argv[1:]:
    D=json.load(open(f'../dedup_{v}.json')); T={nt(r['title']) for r in D}; X={d for r in D for d in r['dois']}; A={r['arxiv'] for r in D if r['arxiv']}
    miss=[h for h in H if not(nt(h['title']) in T or h['key'].replace('https://doi.org/','') in X or h['key'] in A)]
    print(v,'found',len(H)-len(miss),'of',len(H))
    for h in miss: print('   miss',h['title'][:95],'| abs',bool(h['abstract']),'F',match.match(v,'F',h['title'],h['abstract'],True)[1],'U',match.match(v,'U',h['title'],h['abstract'],True)[1])
