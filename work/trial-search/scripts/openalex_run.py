import sys,time,urllib.parse,urllib.request,json
sys.path.insert(0,sys.argv[0].rsplit('/',1)[0]); import strings
LEGS=[int(x) for x in __import__('os').environ.get('LEGS','').split(',') if x]
UA="literature-search-script/1.0"  # generic client name; the runs of 28 Dec 2026 wrongly sent a browser name
def q(v,kind):
    f=lambda ts:'('+' OR '.join(f'"{t}"' if (' ' in t or '-' in t) else t for t in strings.stemmed(ts))+')'
    legs=['('+' AND '.join(f(b) for b in leg)+')' for i,leg in enumerate(getattr(strings,v)[kind]) if i in LEGS or not LEGS]
    return ' OR '.join(legs) if len(legs)>1 else legs[0][1:-1]
def get(u):
    for t in range(2):
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=45); return json.load(r),dict(r.headers)
        except urllib.error.HTTPError as e: print('HTTP',e.code,e.read()[:300],flush=True); time.sleep(5)
        except Exception as e: print('err',e,flush=True); time.sleep(5)
    return None,None
def ab(ix):
    if not ix: return ''
    w={}
    for k,ps in ix.items():
        for p in ps: w[p]=k
    return ' '.join(w[i] for i in sorted(w))
if __name__=='__main__':
    v,kind,out,mode=sys.argv[1:5]; field=sys.argv[5] if len(sys.argv)>5 else 'title_and_abstract.search'
    query=q(v,kind); flt=f"{field}:{query},from_publication_date:2023-01-01,to_publication_date:2026-12-31"
    base="https://api.openalex.org/works?filter="+urllib.parse.quote(flt)
    open(out+'.query.txt','w').write(flt)
    if mode=='count':
        j,h=get(base+"&per-page=1"); print(v,kind,field,j and j['meta']['count'], {k:x for k,x in (h or {}).items() if 'rate' in k.lower() or 'credit' in k.lower()})
        j,h=get(base+"&group_by=publication_year"); print(j and [(g['key'],g['count']) for g in j['group_by']])
        j,h=get(base+"&group_by=type"); print(j and [(g['key'],g['count']) for g in j['group_by']])
    else:
        pg=int(sys.argv[6]) if len(sys.argv)>6 else 1; t0=time.time(); n=0; tot=None   # page= paging: keyless, capped at 10,000 results
        sel="&select=id,doi,title,publication_date,publication_year,type,language,abstract_inverted_index,primary_location,primary_topic"
        while time.time()-t0<50:
            j,h=get(base+sel+f"&per-page=200&page={pg}")
            if not j: print('stopped at page',pg); break
            tot=j['meta']['count']
            with open(out+'.jsonl','a') as fh:
                for w in j['results']:
                    pl=w.get('primary_location') or {}; so=pl.get('source') or {}
                    fh.write(json.dumps(dict(src='openalex',id=w['id'],doi=w.get('doi'),title=w.get('title') or '',abstract=ab(w.get('abstract_inverted_index')),date=w.get('publication_date'),type=w.get('type'),lang=w.get('language'),venue=so.get('display_name'),url=pl.get('landing_page_url'),topic=(w.get('primary_topic') or {}).get('display_name'),field=((w.get('primary_topic') or {}).get('field') or {}).get('display_name')))+'\n')
            n+=len(j['results']); pg+=1
            if (pg-1)*200>=tot or not j['results']: pg=None; break
            time.sleep(1.5)
        print(v,kind,'fetched',n,'of',tot,'next page',pg)
