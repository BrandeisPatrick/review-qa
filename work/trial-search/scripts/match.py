"""Local version of the boolean strings (word boundary, hyphen=space, optional plural), applied to title+abstract."""
import re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import strings
rx=lambda t: r'\b'+re.escape(t.lower().replace('-',' ')).replace(r'\ ',r'\s+')+r"(?:s|es)?\b"
_c={}
def blk(ts):
    k=tuple(ts)
    if k not in _c: _c[k]=re.compile('|'.join(rx(t) for t in ts))
    return _c[k]
norm=lambda s: re.sub(r'[\u2010-\u2015-]',' ',s.lower())
def match(v,kind,title,abstract,detail=False):
    s=norm((title or '')+' . '+(abstract or '')); legs=[[bool(blk(b).search(s)) for b in leg] for leg in getattr(strings,v)[kind]]
    ok=any(all(l) for l in legs); return (ok,legs) if detail else ok
