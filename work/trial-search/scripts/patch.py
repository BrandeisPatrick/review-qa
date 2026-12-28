import re,sys
p=sys.argv[1]; s=open(p).read()
s=s.replace('''f=lambda ts:'('+' OR '.join(f'all:"{t}"' if (' ' in t or '-' in t) else f'all:{t}' for t in ts)+')\'''','''f=lambda ts:'('+' OR '.join(f'all:"{t}"' if (' ' in t or '-' in t) else f'all:{t}' for t in ts if not (t.endswith('s') and t[:-1] in ts))+')\'''')
s=s.replace('''urllib.request.Request("https://export.arxiv.org/api/query",data=data,headers''','''urllib.request.Request("https://export.arxiv.org/api/query?"+data.decode(),headers''')
open(p,'w').write(s)
