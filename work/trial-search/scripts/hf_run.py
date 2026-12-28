import json,time,urllib.parse,urllib.request
UA="literature-search-script/1.0"  # generic client name; the runs of 28 Dec 2026 wrongly sent a browser name
Q=["gui testing","gui bug","gui agent","ui bug","web testing","app testing","mobile app bugs","exploratory testing","usability","ux evaluation","user experience","dark patterns","accessibility","ui design critique","computer use agent","gui"]
seen={}
with open('hf_datasets.jsonl','w') as fh:
    for q in Q:
        u="https://huggingface.co/api/datasets?"+urllib.parse.urlencode(dict(search=q,limit=200,full='true'))
        try: j=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=30))
        except Exception as e: print(q,'err',e); time.sleep(3); continue
        j=[x for x in j if not x.get('private')]; new=0   # the session's own token is attached by the proxy, so drop anything private
        for x in j:
            if x['id'] in seen: continue
            seen[x['id']]=1; new+=1
            fh.write(json.dumps(dict(src='hf',q=q,id=x['id'],created=x.get('createdAt','')[:10],downloads=x.get('downloads'),likes=x.get('likes'),gated=x.get('gated'),lic=[t for t in x.get('tags',[]) if t.startswith('license:')],desc=(x.get('description') or '')[:400]))+'\n')
        print(q,len(j),'new',new); time.sleep(1)
print('unique',len(seen))
