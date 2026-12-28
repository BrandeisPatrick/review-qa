import sys,os,json,time,urllib.parse
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from openalex_run import get,ab
ids=open('holdout_ids.txt').read().split(','); out={}
for i in range(0,len(ids),50):
    j,_=get("https://api.openalex.org/works?per-page=100&select=id,doi,title,abstract_inverted_index&filter=doi:"+'|'.join('10.48550/arxiv.'+x for x in ids[i:i+50])); time.sleep(1.2)
    for w in j['results']: out[w['doi'].split('arxiv.')[-1]]=dict(title=w['title'],abstract=ab(w['abstract_inverted_index']))
print(len(ids),'in OpenAlex under arXiv DOI',len(out)); json.dump(out,open('holdout_oa.json','w'))
