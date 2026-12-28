import json,random,sys
v=sys.argv[1]; S=[r for r in json.load(open(f'../dedup_{v}.json')) if not r['auto_out']]   # sorted by rid already
random.seed(20261228); s=random.sample(S,150)
for i,r in enumerate(s): r['n']=i+1
json.dump(s,open('../sample150.json','w'),indent=1)
o=list(range(150)); random.seed(771); random.shuffle(o); json.dump([s[i]['n'] for i in o],open('../pass2_order.json','w'))
print(len(S),'population')
