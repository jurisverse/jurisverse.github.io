"""Replace CASE lines in a book with rewrites from a file of 'name :: text' lines.
A name listed twice replaces that case's occurrences in order (the last entry repeats).
python3 tools/cases_apply.py 1.4 rewrites/1.4.txt"""
import sys
p,rw=sys.argv[1],sys.argv[2]
new={}
for l in open(rw):
    l=l.strip()
    if not l or l.startswith("#"): continue
    n,_,t=l.partition(" :: "); new.setdefault(n.strip(),[]).append(t.strip())
src=f"src/content/{p}.txt"; lines=open(src).read().split("\n"); done={}
for i,l in enumerate(lines):
    if l.startswith("CASE: "):
        n=l[6:].partition(" :: ")[0].strip()
        if n in new:
            k=done.get(n,0); q=new[n]; lines[i]=f"CASE: {n} :: {q[min(k,len(q)-1)]}"; done[n]=k+1
open(src,"w").write("\n".join(lines))
total=sum(1 for l in lines if l.startswith("CASE: "))
names={l[6:].partition(" :: ")[0].strip() for l in lines if l.startswith("CASE: ")}
print(f"{p}: replaced {sum(done.values())} of {total}; not in book: {sorted(set(new)-names)}; not rewritten: {sorted(names-set(new))}")
