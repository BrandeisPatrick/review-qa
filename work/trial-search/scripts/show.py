import json,sys
s={r['n']:r for r in json.load(open('../sample150.json'))}; order=json.load(open('../pass2_order.json')) if sys.argv[1]=='2' else sorted(s)
a,b=int(sys.argv[2]),int(sys.argv[3]); L=int(sys.argv[4]) if len(sys.argv)>4 else 900
for n in order[a:b]:
    r=s[n]; print(f"#{n} [{r['date'][:4]}|{'/'.join(r['types'])}|{r['venue']}] {r['title']}\n   {r['abstract'][:L]}{'...' if len(r['abstract'])>L else ''}\n")
