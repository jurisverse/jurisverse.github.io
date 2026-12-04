import re, json, sys
sys.path.insert(0,'src')
from build import slug
BOOKS={"1.1":"contracts-1","1.2":"constitution-1","1.3":"torts","1.4":"crimes-1","1.5":"family-1","2.1":"contracts-2","2.2":"constitution-2","2.3":"environmental","2.4":"jurisprudence","2.5":"administrative","3.1":"property","3.2":"labour-1","3.3":"company","3.4":"pil","3.5":"interpretation","4.1":"labour-2","4.2":"family-2","4.3":"taxation","4.4":"ipr","4.5":"land","5.1":"cpc","5.2":"bnss","5.3":"bsa","5.4":"banking","5.5":"media","6.1":"drafting","6.2":"ethics","6.3":"adr","6.4":"moot","6.5":"penology"}
def key(n):
    n=re.sub(r"\(.*?\)","",n).lower()
    n=re.sub(r"\bv\.?\b|\bvs\.?\b"," v ",n); n=re.sub(r"[^a-z0-9 ]"," ",n)
    return " ".join(n.split())
out={}
for p,f in BOOKS.items():
    title=None; unit=None; utitle=None
    for line in open(f"src/content/{p}.txt"):
        s=line.strip()
        if s.startswith("@title "): title=s[7:]
        m=re.match(r"^# (\d+) \| (.+)",s)
        if m: unit,utitle=m.group(1),m.group(2)
        if s.startswith("CASE: "):
            name,_,txt=s[6:].partition("::"); name=name.strip()
            y=re.search(r"\((\d{4})\)",name)
            k=key(name)
            e=out.setdefault(k,{"name":name,"year":int(y.group(1)) if y else None,"refs":[]})
            e["refs"].append({"paper":p,"file":f,"book":title,"unit":unit,"utitle":utitle,"cid":"c-"+slug(name),"text":txt.strip()})
json.dump(out,open("/tmp/cases.json","w"),indent=1)
multi=sorted(out.values(),key=lambda e:-len({r['file'] for r in e['refs']}))
print(len(out),"unique cases;", sum(1 for e in out.values() if len({r['file'] for r in e['refs']})>1),"in 2+ books")
for e in multi[:60]: print(len({r['file'] for r in e['refs']}), e['name'], "|", ",".join(sorted({r['paper'] for r in e['refs']})))
