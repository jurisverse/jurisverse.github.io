import json, re, sys
sys.path.insert(0,'/home/claude/lm'); 
d=json.load(open('/tmp/cases.json'))
def key(n):
    n=re.sub(r"\(.*?\)","",n).lower()
    n=re.sub(r"\bv\.?\b|\bvs\.?\b"," v ",n); n=re.sub(r"[^a-z0-9 ]"," ",n)
    return " ".join(n.split())
# index exact names too (key() drops parentheses which loses years/qualifiers)
byname={}
for k,e in d.items():
    for r in e['refs']: pass
    byname[e['name']]=k
out=[]; missing=[]; n=0
for line in open('src/content/landmarks.sel.txt'):
    s=line.rstrip("\n")
    if not s.startswith("= "): out.append(s); continue
    body=s[2:]; pick=None
    m=re.search(r"\s@(\S+)$",body)
    if m: pick=m.group(1); body=body[:m.start()]
    names=[x.strip() for x in body.split(" | ")]
    refs=[]
    for nm in names:
        k=byname.get(nm) or (key(nm) if key(nm) in d else None)
        if not k: missing.append(nm); continue
        refs+=d[k]['refs']
    if not refs: continue
    n+=1
    pool=[r for r in refs if r['paper']==pick] or refs
    text=max((r['text'] for r in pool), key=len)
    seen=set(); links=[]
    for r in refs:
        if (r['file'],r['unit']) in seen: continue
        seen.add((r['file'],r['unit']))
        links.append(f"[{r['book']}, Unit {r['unit']}](https://jurisverse.github.io/{r['file']}.html#{r['cid']})")
    sep = " || " if " || " in text else " "
    out.append(f"CASE: {names[0]} :: {text}{sep}Read more: {'; '.join(links)}.")
open('src/content/landmarks.txt','w').write("\n".join(out)+"\n")
print(n,"cases; missing:",missing)
