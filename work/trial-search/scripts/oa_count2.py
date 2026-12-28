import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from oa_count import count,f
CS=',primary_topic.field.id:17'
KU="doi:10.1145/3613904.3642481|10.1007/978-3-032-05005-2_20|10.1109/icse55347.2025.00138|10.48550/arxiv.2605.18302|10.48550/arxiv.2512.03568|10.1145/3742413.3789111|10.1145/3830398.3830609|10.48550/arxiv.2604.26020|10.48550/arxiv.2612.36825"
A=["language model","LLM","MLLM","VLM","multimodal model","foundation model","GPT","ChatGPT","generative AI","agent","computer use"]
Cn=["GUI","UI","user interface","Android","iOS","mobile app","mobile application","web app","web application","website","web page","webpage","screenshot"]
BF=["GUI testing","UI testing","app testing","web testing","mobile testing","software testing","exploratory testing","automated testing","test automation","test generation","quality assurance","test case","test script","bug","defect","crash"]
BF2=["GUI test","UI test","app test","web test","mobile test","software test","exploratory test","automated test","test automation","test generation","test case","test script","test oracle","functional test","end-to-end test","regression test","testing agent","bug","defect","crash"]
S=["usability test","usability evaluation","usability issue","usability problem","usability inspection","usability assessment","usability defect","usability feedback","UX evaluation","UX test","UX issue","user testing","heuristic evaluation","cognitive walkthrough","UI evaluation","design critique","design feedback","dark pattern","deceptive design","synthetic user","synthetic participant","simulated user","user simulation","accessibility issue","accessibility evaluation","accessibility testing","accessibility violation"]
X=["UX research","usability test","heuristic evaluation","cognitive walkthrough"]
t=[("F: agent added",f"{f(A)} AND {f(BF)} AND {f(Cn)}"),("F2",f"{f(A)} AND {f(BF2)} AND {f(Cn)}"),
 ("U: S AND C+interface",f"{f(A)} AND {f(S)} AND {f(Cn+['interface'])}"),("U: X no C",f"{f(A)} AND {f(X)}"),("U: both",f"{f(A)} AND (({f(S)} AND {f(Cn+['interface'])}) OR {f(X)})"),
 ("U: both + AI",f"{f(A+['AI'])} AND (({f(S)} AND {f(Cn+['interface'])}) OR {f(X)})"),("F2 + AI",f"{f(A+['AI'])} AND {f(BF2)} AND {f(Cn)}")]
for n,q in t: print(n,'all',count(q),'CS',count(q,CS),'known U of 9:',count(q,','+KU) if n[0]=='U' else '-',flush=True)
