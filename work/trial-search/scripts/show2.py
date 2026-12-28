import json,sys
s={r['n']:r for r in json.load(open('../sample150.json'))}; order=json.load(open('../pass2_order.json')); a,b,L=map(int,sys.argv[1:4])
for p in range(a,b):
    r=s[order[p]]; t=r['abstract']; print(f"p{p+1}. {r['title'][:150]} || {t[:L//2]}{' [...] '+t[-L//2:] if len(t)>L else t[L//2:]}")
