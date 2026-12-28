import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from oa_count import count,f; import strings
A,B,C=[strings.stemmed(x) for x in strings.V2['U'][0]]
base=count(f"{f(A)} AND {f(B)} AND {f(C)}"); print('U leg0',base,flush=True)
for add in (['A/B test'],['simulate user'],['persona'],['interface evaluation','interface assessment','UI quality','interface quality'],['A/B test','simulate user','interface evaluation','interface assessment','UI quality','design evaluation','design feedback']):
    print(add,count(f"{f(A)} AND {f(B+add)} AND {f(C)}"),flush=True)
