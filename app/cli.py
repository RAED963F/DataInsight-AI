import argparse,json
from pathlib import Path
from .core import load,profile
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("csv",type=Path);p.add_argument("--group",default="");p.add_argument("--measure",default="");p.add_argument("--out",type=Path,required=True);a=p.parse_args()
 r=profile(load(a.csv.read_bytes()),a.group,a.measure)
 a.out.write_text(json.dumps(r,ensure_ascii=False,indent=2,allow_nan=False),encoding="utf-8")
