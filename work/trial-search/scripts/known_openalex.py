import json,re,time,urllib.parse,urllib.request,xml.etree.ElementTree as ET,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from openalex_run import get,ab
ns={'a':'http://www.w3.org/2005/Atom'}; out=[]
kn=[(e.find('a:id',ns).text.split('/abs/')[-1],' '.join(e.find('a:title',ns).text.split())) for e in ET.parse('known_arxiv.xml').getroot().findall('a:entry',ns)]
kn.append(('10.1145/3613904.3642481','SimUser: Generating Usability Feedback by Simulating Various Users Interacting with Mobile Applications'))
nt=lambda s: re.sub(r'[^a-z0-9]','',s.lower())
for i,t in kn:
    q=re.sub(r'[^\w\s-]',' ',t)
    j,_=get("https://api.openalex.org/works?filter=title.search:"+urllib.parse.quote(q)+"&per-page=5&select=id,doi,title,publication_date,type,abstract_inverted_index,primary_location")
    ms=[w for w in (j or {}).get('results',[]) if nt(w['title'] or '')[:40]==nt(t)[:40]]
    print(i,'|',t[:60],'|',[(w['id'].split('/')[-1],w['doi'],bool(w['abstract_inverted_index']),w['type'].split('/')[-1]) for w in ms],flush=True)
    for w in ms: out.append(dict(known=i,id=w['id'],doi=w['doi'],title=w['title'],abstract=ab(w['abstract_inverted_index'])))
    time.sleep(1.1)
json.dump(out,open('known_openalex.json','w'))
