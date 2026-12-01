"""Build the optional C++17 scanner and produce complete finite-population counts."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
MISSING = 65535
SCOPES = ("all_uncensored", "all_censored", "both_observed", "both_by_6k")
JOBS = [(k,d,(k//8, k//4, k//2)) for k in (12,16) for d in (1,5,7,13,61)]
JOBS += [(20,1,(2,3,4,5,6,8,10)),(22,1,(2,3,4,5,6,8,11)),
         (24,1,(3,4,5,6,8,10,12)),(26,1,(3,4,6,8,10,13)),(28,1,(3,7,14,18))]

def parse(output):
    rows = {}
    for line in output.splitlines():
        k,d,m,idx,members,misses,mixed,mixed_misses,errors,meet,miss,cell,t,u,e0,e1,e2 = map(int,line.split())
        data = dict(members=members,misses=misses,mixed_cells=mixed,
                    misses_in_mixed_cells=mixed_misses,optimal_errors=errors)
        if meet:
            data["witness"] = dict(meeting_seed=meet,miss_seed=miss,bin=cell,
                                   clocks=[None if j==MISSING else j for j in (t,u)])
        if idx==2:
            data["errors_with_landing_site"] = dict(left=e0,right=e1,both=e2)
        key = (k,d,m)
        rows.setdefault(key,dict(k=k,d=d,m=m))[SCOPES[idx]] = data
    return list(rows.values())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-rank",type=int,default=28)
    parser.add_argument("--output",type=Path,default=HERE/"explore_clock_cells.json")
    args = parser.parse_args()
    rows = []
    with tempfile.TemporaryDirectory() as temp:
        binary = Path(temp)/"census"
        subprocess.run([os.environ.get("CXX","c++"),"-std=c++17","-O3",
                        str(HERE/"explore_clock_cells.cpp"),"-o",str(binary)],check=True)
        for k,d,widths in JOBS:
            if k>args.max_rank: continue
            cmd = [str(binary),str(k),str(d),str(int(d!=1)),*map(str,widths)]
            output = subprocess.check_output(cmd,text=True)
            if d==1 and k<=16:
                direct = subprocess.check_output([*cmd[:3],"1",*cmd[4:]],text=True)
                if direct!=output:
                    raise ValueError(f"root-depth and independent-clock scans differ at {k=}")
            rows.extend(parse(output))
            print("complete",k,d,widths,flush=True)
    args.output.write_text(json.dumps(dict(scopes=list(SCOPES),rows=rows),
                                      separators=(",",":"),sort_keys=True)+"\n")


if __name__=="__main__":
    main()
