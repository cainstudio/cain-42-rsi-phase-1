#!/usr/bin/env python3
"""Standalone verifier for RSI-PD-1. Imports only the standard library.
Recomputes every cell mean and every hypothesis from ROWS.jsonl.
"""
import json, hashlib, math, statistics, sys, os

def main(root="."):
    root=os.path.abspath(root)
    rows=[json.loads(l) for l in open(os.path.join(root,"ROWS.jsonl"))]
    an=json.load(open(os.path.join(root,"ANALYSIS.json")))
    pre=json.load(open(os.path.join(root,"PREREGISTRATION.json")))
    salts=json.load(open(os.path.join(root,"SALTS.json")))
    checks=[]; fail=[]
    def ck(name,ok,detail=""):
        checks.append({"check":name,"ok":bool(ok),"detail":str(detail)[:160]})
        if not ok: fail.append(name)
    ck("salt commitment", hashlib.sha256(salts["salt"].encode()).hexdigest()==pre["salt_commitment"])
    def final(seed,cap,dev,arm):
        xs=[r for r in rows if r["seed"]==seed and r["cap"]==cap and r["dev_n"]==dev and r["arm"]==arm]
        return max(xs,key=lambda r:r["gen"])["sealed_solved"]
    seeds=sorted({r["seed"] for r in rows})
    ck("seed count", len(seeds)==20, len(seeds))
    ck("row count", len(rows)==an["rows"], len(rows))
    for cap in [6,12,24]:
        for dev in [4,8,16]:
            for arm in ["EVOLVED","FROZEN","RANDOM","ORACLE"]:
                m=round(statistics.mean([final(s,cap,dev,arm) for s in seeds]),4)
                ck(f"cell {cap}|{dev}|{arm}", abs(m-an["cells"][f"{cap}|{dev}|{arm}"]["mean_final"])<1e-6, m)
    def col(cap,dev,arm): return [final(s,cap,dev,arm) for s in seeds]
    def paired(a,b):
        d=[x-y for x,y in zip(a,b)]; w=sum(1 for x in d if x>0); l=sum(1 for x in d if x<0); n=w+l
        p=sum(math.comb(n,k) for k in range(w,n+1))/2**n if n else 1.0
        return round(statistics.mean(d),4), w, l, round(p,8)
    md,w,l,p=paired(col(12,8,"EVOLVED"),col(12,8,"FROZEN"))
    ck("H1 cap12", abs(md-an["hypotheses"]["H1_compounding"]["cap12"]["mean_diff"])<1e-6, md)
    md,w,l,p=paired(col(24,8,"EVOLVED"),col(24,8,"FROZEN"))
    ck("H1 cap24", abs(md-an["hypotheses"]["H1_compounding"]["cap24"]["mean_diff"])<1e-6, md)
    md,w,l,p=paired(col(24,16,"EVOLVED"),col(12,16,"EVOLVED"))
    ck("H2 capacity", abs(md-an["hypotheses"]["H2_capacity"]["mean_diff"])<1e-6, md)
    md,w,l,p=paired(col(24,16,"EVOLVED"),col(24,4,"EVOLVED"))
    ck("H3 signal", abs(md-an["hypotheses"]["H3_signal"]["mean_diff"])<1e-6, md)
    md,w,l,p=paired(col(24,16,"EVOLVED"),col(24,16,"RANDOM"))
    ck("H4 random", abs(md-an["hypotheses"]["H4_random_control"]["mean_diff"])<1e-6, md)
    viol=[f"{c}|{d}" for c in [6,12,24] for d in [4,8,16]
          if statistics.mean(col(c,d,"ORACLE")) < statistics.mean(col(c,d,"EVOLVED"))]
    ck("H5 oracle bound", viol==an["hypotheses"]["H5_oracle_bound"]["violations"], viol)
    # manifest
    man=json.load(open(os.path.join(root,"MANIFEST.json")))
    for f,h in man["files"].items():
        ck("manifest "+f, hashlib.sha256(open(os.path.join(root,f),"rb").read()).hexdigest()==h)
    leaves=[hashlib.sha256((f+":"+h).encode()).hexdigest() for f,h in sorted(man["files"].items())]
    while len(leaves)>1:
        if len(leaves)%2: leaves.append(leaves[-1])
        leaves=[hashlib.sha256((leaves[i]+leaves[i+1]).encode()).hexdigest() for i in range(0,len(leaves),2)]
    ck("merkle root", leaves[0]==open(os.path.join(root,"MERKLE_ROOT.txt")).read().strip())
    out={"schema":"cain42.rsi_phase.verify.v1","ok":not fail,"checks":len(checks),
         "passed":sum(1 for c in checks if c["ok"]),"failed":fail,
         "verdict":an["verdicts"]}
    print(json.dumps(out,indent=1)); return 0 if not fail else 1

if __name__=="__main__":
    raise SystemExit(main(sys.argv[1] if len(sys.argv)>1 else "."))
