from pathlib import Path
import json,sys
P,Q=(json.loads((Path(d)/"trace.json").read_text()) for d in sys.argv[1:3])
assert [P["sha"],Q["sha"]]==["4ede02f15b2936a894c277b66479ba7462f1e32c9ebaa38e318e9690655d51f0","585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777"]
assert set(P['rows'])==set(Q['rows'])=={f"{w}-{t}-1" for w in (740,800) for t in ("ally","enemy")}
out={}
for k, rows in P["rows"].items():
 other=Q["rows"][k]
 assert len(rows)==len(other)==120
 keys=["ts","roster","gameRng","events","portal"]
 assert all(all(a[key]==b[key] for key in keys) for a,b in zip(rows,other))
 hits=[]
 for i,r in enumerate(other):
  h=[e for e in r["events"] if e["name"]=="applyHit"]
  if not h: continue
  assert len(h)==2 and {e["args"][0][1] for e in h}=={"ally","enemy"}
  assert all(e["args"][1][3]-e["after"][1][3]==23 for e in h)
  assert r["a"]["hp"]==r["b"]["hp"] and r["portal"]==[39819,39819]
  hits.append([i,round(r["ts"],3),r["a"]["hp"],[e["args"][0][1] for e in h]])
 assert [x[:3] for x in hits]==[[25,1.04,89],[50,2.04,66],[75,3.04,43],[100,4.04,20]]
 out[k]=hits
print(json.dumps({"pins":[P["sha"],Q["sha"]],"pairedRows":480,"hits":out},indent=2))
