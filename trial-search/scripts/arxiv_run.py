import sys,time,urllib.parse,urllib.request,json,xml.etree.ElementTree as ET,importlib
sys.path.insert(0,sys.argv[0].rsplit('/',1)[0]); import strings
UA="literature-search-script/1.0"  # generic client name; the runs of 28 Dec 2026 wrongly sent a browser name
ns={'a':'http://www.w3.org/2005/Atom','o':'http://a9.com/-/spec/opensearch/1.1/','x':'http://arxiv.org/schemas/atom'}
def q(v,kind,leg=0,part=0,nparts=1):
    bs=[strings.stemmed(b) for b in getattr(strings,v)[kind][leg]]; bs[0]=bs[0][part::nparts]
    f=lambda ts:'('+' OR '.join(f'all:"{t}"' if (' ' in t or '-' in t) else f'all:{t}' for t in ts)+')'
    return ' AND '.join(f(b) for b in bs)+" AND submittedDate:[202301010000 TO 202612312359]"
def fetch(query,start,n):
    data=urllib.parse.urlencode(dict(search_query=query,start=start,max_results=n,sortBy='submittedDate',sortOrder='descending')).encode()
    for t in range(2):
        try:
            r=urllib.request.urlopen(urllib.request.Request("https://export.arxiv.org/api/query?"+data.decode(),headers={'User-Agent':UA}),timeout=50); return r.read()
        except Exception as e: print('err',e,flush=True); time.sleep(10)
    return None
if __name__=='__main__':
    v,kind,leg,part,nparts,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]
    query=q(v,kind,leg,part,nparts); open(out+f'.leg{leg}.part{part}.query.txt','w').write(query); start=0; n=200
    while True:
        t=time.time(); b=fetch(query,start,n)
        if b is None: print('FAILED',v,kind,leg,part,'at',start); break
        r=ET.fromstring(b); tot=int(r.find('o:totalResults',ns).text); es=r.findall('a:entry',ns)
        with open(out+'.jsonl','a') as fh:
            for e in es:
                g=lambda k:(e.find(k,ns).text if e.find(k,ns) is not None else None)
                fh.write(json.dumps(dict(src='arxiv',id=g('a:id').split('/abs/')[-1],title=' '.join(g('a:title').split()),abstract=' '.join(g('a:summary').split()),date=g('a:published')[:10],cats=[c.get('term') for c in e.findall('a:category',ns)],doi=g('x:doi'),comment=g('x:comment')))+'\n')
        print(v,kind,'leg',leg,'part',part,'total',tot,'start',start,'got',len(es),f'{time.time()-t:.1f}s',flush=True)
        start+=n
        if start>=tot or not es: break
        time.sleep(5)
