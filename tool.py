# Created and owned by Shoukhin.
"""Integrate normalized power observations over accepted intervals."""
import argparse,json
from fractions import Fraction
def integer(x,lo=0,hi=2**63-1):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def q(x):return None if x is None else {"numerator":x.numerator,"denominator":x.denominator}
def integrate(d):
    if not isinstance(d,dict):raise ValueError("object required")
    gap=integer(d.get("max_gap_seconds"),1);samples=d.get("samples")
    if not isinstance(samples,list) or not 1<=len(samples)<=200000:raise ValueError("invalid samples")
    previous=None;covered=excluded=area2=gaps=0;first=None
    for x in samples:
        if not isinstance(x,dict):raise ValueError("invalid sample")
        t=integer(x.get("at"));p=integer(x.get("power_mw"),0,10**15)
        if first is None:first=t
        if previous is not None:
            a,b=previous;dt=t-a
            if dt<=0:raise ValueError("timestamps must increase")
            if dt>gap:excluded+=dt;gaps+=1
            else:covered+=dt;area2+=(b+p)*dt
        previous=t,p
    return {"sample_count":len(samples),"observed_span_seconds":previous[0]-first,
            "covered_seconds":covered,"excluded_seconds":excluded,"excluded_gap_count":gaps,
            "estimated_energy_mwh":q(Fraction(area2,7200)),
            "mean_power_mw":q(Fraction(area2,2*covered)) if covered else None}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:r=integrate(json.load(f))
        print(json.dumps(r,indent=2))
    except (OSError,ValueError):p.error("invalid power observations")
if __name__=="__main__":main()
