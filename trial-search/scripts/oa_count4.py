import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from oa_count import count,f; import strings
st=strings.stemmed; A,B,C=[st(x) for x in strings.V2['F'][0]]; UA_,UB,UC=[st(x) for x in strings.V2['U'][0]]; X=st(strings.V2['U'][1][1])
G=["video game","game testing","playtesting","playtest","game engine"]
print('F V2',count(f"{f(A)} AND {f(B)} AND {f(C)}"),flush=True)
print('F + games in C',count(f"{f(A)} AND {f(B)} AND {f(C+G)}"),flush=True)
print('F + games + desktop/end-user words',count(f"{f(A)} AND {f(B)} AND {f(C+G+['desktop application','web automation','web interface','virtual reality'])}"),flush=True)
print('F + exploratory testing without C',count(f"{f(A)} AND {f(['exploratory test','playtesting','game testing'])}"),flush=True)
print('U V2',count(f"({f(UA_)} AND {f(UB)} AND {f(UC)}) OR ({f(UA_)} AND {f(X)})"),flush=True)
print('U + usability inspection, UX critique, UX evaluator, web accessibility',count(f"({f(UA_)} AND {f(UB)} AND {f(UC)}) OR ({f(UA_)} AND {f(X+['usability inspection','UX critique','UX evaluator','web accessibility'])})"),flush=True)
