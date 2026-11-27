"""Offline rehearsal timing estimates. No network or stored personal text."""
import argparse,math,re
def estimate(text,rate=130,pause_seconds=0):
    if not math.isfinite(rate) or rate<=0: raise ValueError("rate must be positive and finite")
    if not math.isfinite(pause_seconds) or pause_seconds<0: raise ValueError("pauses must be nonnegative and finite")
    words=len(re.findall(r"\b[\w]+(?:['’-][\w]+)*\b",text,flags=re.UNICODE))
    return {"words":words,"estimated_seconds":round(words/rate*60+pause_seconds,1)}
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file",help="UTF-8 text file on your own machine")
    p.add_argument("--rate",type=float,default=130)
    p.add_argument("--pauses",type=float,default=0)
    a=p.parse_args()
    from pathlib import Path
    try: print(estimate(Path(a.file).read_text(encoding="utf-8"),a.rate,a.pauses))
    except ValueError as e: p.error(str(e))
