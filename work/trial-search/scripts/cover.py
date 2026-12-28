import sys,os,time,json,urllib.parse,urllib.request
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from openalex_run import get,UA
def oa(f):
    j,_=get("https://api.openalex.org/works?filter="+urllib.parse.quote(f)+"&per-page=1&select=id"); time.sleep(1.2); return j['meta']['count'] if j else None
def cr(p,extra=''):
    u="https://api.crossref.org/works?rows=0&"+urllib.parse.urlencode({'filter':f'prefix:{p},from-pub-date:2023-01-01,until-pub-date:2026-12-31{extra}'})
    for t in range(2):
        try: j=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=45)); time.sleep(3); return j['message']['total-results']
        except Exception as e: time.sleep(12)
base='from_publication_date:2023-01-01,to_publication_date:2026-12-31,title.search:(testing OR usability OR "user interface" OR GUI)'
for n,p in (('ACM','10.1145'),('IEEE','10.1109'),('Springer','10.1007'),('Elsevier','10.1016'),('MDPI','10.3390')):
    a=oa(f'doi_starts_with:{p},{base}'); b=oa(f'doi_starts_with:{p},{base},has_abstract:true'); print(n,p,'OpenAlex titles with test/usability/GUI words:',a,'with abstract',b,f'{100*b/a:.0f}%' if a else '',flush=True)
for n,p in (('ACM','10.1145'),('IEEE','10.1109')):
    a,b=cr(p),cr(p,',has-abstract:true'); print(n,'Crossref all 2023-26',a,'with abstract',b,flush=True)
