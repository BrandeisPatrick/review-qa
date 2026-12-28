import json,math,collections
order=json.load(open('../pass2_order.json')); c={p:'O7' for p in range(1,151)}
def st(code,*ps):
    for p in ps: c[p]=code
st('I',30,35,36,38,40,47,56,57,72,84,87,100,150)
st('U',7,16,26,59,81,88,90,114,115,123,131,136,145,147,149)
st('O1',49); st('O2',6,14,25,27,29,54,58,62,74,75,79,80,92,101,109,111,113,117,122,124)
st('O3',28,33,61,73,91,99,108,146); st('O4',2,10,17,44,66,76); st('O6',21,119,128,143); st('O8',107); st('R',89,135)
b={order[p-1]:x for p,x in c.items()}; json.dump(b,open('../pass2.json','w'))
a={int(k):x for k,x in json.load(open('../pass1.json')).items()}; s={r['n']:r for r in json.load(open('../sample150.json'))}
def kap(f):
    A=[f(a[n]) for n in range(1,151)]; B=[f(b[n]) for n in range(1,151)]; po=sum(x==y for x,y in zip(A,B))/150; ca,cb=collections.Counter(A),collections.Counter(B); pe=sum(ca[k]*cb[k] for k in ca)/150**2; return sum(x==y for x,y in zip(A,B)),round(100*po,1),round((po-pe)/(1-pe),3)
keep=lambda x:x in('I','U')
print('keep/leave out',kap(keep)); print('I/U/out',kap(lambda x:x if keep(x) else 'out')); print('all codes',kap(lambda x:x))
print('pass1',collections.Counter(a.values()),'keep',sum(map(keep,a.values()))); print('pass2',collections.Counter(b.values()),'keep',sum(map(keep,b.values())))
for n in range(1,151):
    if a[n]!=b[n]: print('  differ',n,a[n],b[n],s[n]['title'][:80])
def w(k,n=150,z=1.96):
    p=k/n; d=1+z*z/n; m=(p+z*z/2/n)/d; h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/d; return p,m-h,m+h
N=3492
for nm,k in (('keep pass1',sum(map(keep,a.values()))),('keep pass2',sum(map(keep,b.values()))),('kept in both',sum(keep(a[n]) and keep(b[n]) for n in a)),('kept in either',sum(keep(a[n]) or keep(b[n]) for n in a)),('I pass1',sum(x=='I' for x in a.values())),('I both',sum(a[n]=='I'==b[n] for n in a)),('review R',2)):
    p,l,h=w(k); print(f'{nm}: {k}/150 = {100*p:.1f}% ({100*l:.1f}-{100*h:.1f}) -> of {N}: {p*N:.0f} ({l*N:.0f}-{h*N:.0f})')
K=[n for n in a if keep(a[n])]
print('kept by source',collections.Counter('+'.join(s[n]['srcs']) for n in K)); print('kept by kind',collections.Counter('+'.join(s[n]['kinds']) for n in K),'sample kinds',collections.Counter('+'.join(r['kinds']) for r in s.values())); print('kept by OpenAlex field',collections.Counter(s[n]['field'] for n in K)); print('sample field',collections.Counter(r['field'] for r in s.values()).most_common(6)); print('kept year',collections.Counter(s[n]['date'][:4] for n in K)); print('kept no abstract',[n for n in K if len(s[n]['abstract'])<40]); print('kept types',collections.Counter('/'.join(s[n]['types']) for n in K))
for n in (59,97): print(n,s[n]['abstract'][-700:])
