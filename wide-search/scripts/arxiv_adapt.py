"""arXiv runner that halves the AI block and the testing block whenever the server answers 5xx (long queries time out)."""
import sys,time,json,os,xml.etree.ElementTree as ET,urllib.parse,urllib.request
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import strings
from arxiv_run import ns,UA
v,kind,leg,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]
bs=[strings.stemmed(b) for b in getattr(strings,v)[kind][leg]]
f=lambda ts:'('+' OR '.join(f'all:"{t}"' if (' ' in t or '-' in t) else f'all:{t}' for t in ts)+')'
mk=lambda bs:' AND '.join(f(b) for b in bs)+" AND submittedDate:[202401010000 TO 202612312359]"
def get(q,start):
    d=urllib.parse.urlencode(dict(search_query=q,start=start,max_results=200,sortBy='submittedDate',sortOrder='descending'))
    for t in range(2):
        try: return urllib.request.urlopen(urllib.request.Request("https://export.arxiv.org/api/query?"+d,headers={'User-Agent':UA}),timeout=60).read(),None
        except urllib.error.HTTPError as e:
            err=e.code
            if e.code==429: time.sleep(20); continue
            break
        except Exception as e: err=str(e); break
    return None,err
A,B=bs[0],bs[1]; h=lambda x:[x[::2],x[1::2]]
queue=[(a,b) for a in h(A) for b in (h(B) if len(B)>8 else [B])]; i=0; log=open(out+f'.leg{leg}.queries.txt','a')
while queue:
    a,b=queue.pop(0); q=mk([a,b]+bs[2:]); start=0
    while True:
        t=time.time(); x,err=get(q,start)
        if x is None:
            print('ERR',err,len(a),len(b),'start',start,f'{time.time()-t:.0f}s',flush=True); time.sleep(8)
            if start>0: queue.insert(0,(a,b)); i+=1; print('  retry whole piece',flush=True); 
            elif max(len(a),len(b))>1: queue[:0]=[(a2,b) for a2 in h(a)] if len(a)>=len(b) else [(a,b2) for b2 in h(b)]
            else: print('GAVE UP',a,b,flush=True)
            if i>8: queue=[]; print('TOO MANY RETRIES')
            break
        r=ET.fromstring(x); tot=int(r.find('o:totalResults',ns).text); es=r.findall('a:entry',ns)
        with open(out+'.jsonl','a') as fh:
            for e in es:
                g=lambda k:(e.find(k,ns).text if e.find(k,ns) is not None else None)
                fh.write(json.dumps(dict(src='arxiv',id=g('a:id').split('/abs/')[-1],title=' '.join(g('a:title').split()),abstract=' '.join(g('a:summary').split()),date=g('a:published')[:10],cats=[c.get('term') for c in e.findall('a:category',ns)],doi=g('x:doi'),comment=g('x:comment')))+'\n')
        print(v,kind,'leg',leg,'A',len(a),'B',len(b),'total',tot,'start',start,'got',len(es),f'{time.time()-t:.0f}s',flush=True); start+=200; time.sleep(5)
        if start>=tot or not es: log.write(q+'\n'); log.flush(); break
print('DONE',v,kind,leg,flush=True)
