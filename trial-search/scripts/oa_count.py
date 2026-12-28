import sys,os,time,urllib.parse,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from openalex_run import get
f=lambda ts:'('+' OR '.join(f'"{t}"' if (' ' in t or '-' in t) else t for t in ts)+')'
def count(q,extra=''):
    j,_=get("https://api.openalex.org/works?filter="+urllib.parse.quote(f"title_and_abstract.search:{q},from_publication_date:2023-01-01,to_publication_date:2026-12-31{extra}")+"&per-page=1&select=id"); time.sleep(1.2)
    return j['meta']['count'] if j else None
if __name__=='__main__':
    import strings; V=strings.V1; A,BU,C=V['A'],V['BU'],V['C']
    KN="doi:10.1145/3613904.3642481|10.1007/978-3-032-05005-2_20|10.1109/icse55347.2025.00138|10.48550/arxiv.2605.18302|10.48550/arxiv.2512.03568|10.1145/3742413.3789111|10.1145/3830398.3830609|10.48550/arxiv.2604.26020|10.48550/arxiv.2612.36825"
    print('V1 U known (of 9 indexed):',count(f"{f(A)} AND {f(BU)} AND {f(C)}",','+KN))
    CS=',primary_topic.field.id:17'
    strong=["usability testing","usability test","usability evaluation","usability issue","usability problem","usability inspection","usability assessment","usability defect","usability feedback","UX evaluation","UX testing","UX issue","UX research","user testing","heuristic evaluation","cognitive walkthrough","UI evaluation","design critique","design feedback","dark pattern","deceptive design","synthetic user","synthetic participant","simulated user","user simulation","accessibility issue","accessibility evaluation","accessibility testing","accessibility violation"]
    C2=C+["interface"]
    A2=["language model","LLM","MLLM","VLM","multimodal model","foundation model","GPT","ChatGPT","generative AI","agentic","computer use"]
    for nm,q,ex in [("V1 U",f"{f(A)} AND {f(BU)} AND {f(C)}",''),("V1 U, CS only",f"{f(A)} AND {f(BU)} AND {f(C)}",CS),
                    ("strong AND C",f"{f(A2)} AND {f(strong)} AND {f(C)}",''),("strong AND C2",f"{f(A2)} AND {f(strong)} AND {f(C2)}",''),("strong AND C2, CS",f"{f(A2)} AND {f(strong)} AND {f(C2)}",CS),
                    ("strong no C",f"{f(A2)} AND {f(strong)}",''),("strong no C, CS",f"{f(A2)} AND {f(strong)}",CS)]:
        print(nm,count(q,ex),'known',count(q,ex+','+KN),flush=True)
