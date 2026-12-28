import json
c={n:'O7' for n in range(1,151)}
def st(code,*ns):
    for n in ns: c[n]=code
st('I',5,18,23,24,59,68,69,80,97,101,114)
st('U',50,6,13,20,22,40,52,62,63,71,88,111,118,120,138)
st('O1',33,86); st('O2',12,15,27,36,42,44,49,51,56,60,75,76,77,81,95,96,99,107,136)
st('O3',11,30,31,35,38,73,92,98); st('O4',83,116,122); st('O6',110,124,139,144); st('O8',43,135); st('R',21,141)
json.dump(c,open('../pass1.json','w'))
import collections; print(collections.Counter(c.values()))
