#!/usr/bin/env python3
"""Score a Trooper MicroSquirt .mlg on the Rev I watch items. Usage: score_log.py log.mlg..."""
import sys, statistics as st, mlg

def events(mask, t, gap):
    out=[]
    for i,m in enumerate(mask):
        if not m: continue
        if out and t[i]-t[out[-1][1]]<gap: out[-1][1]=i
        else: out.append([i,i])
    return out

def score(path):
    d=mlg.read(path); t,rpm,tps,afr,clt,tdot=(d[k] for k in ('Time','RPM','TPS','AFR','CLT','TPSdot'))
    N=len(t)
    # engine "has been running" = above 600 rpm within the previous 3 s
    run=[]; last=-99
    for i in range(N):
        if rpm[i]>600: last=t[i]
        run.append(t[i]-last<3)
    closed=sorted(tps)[int(N*.05)]+1.5
    low=events([run[i] and rpm[i]<750 for i in range(N)],t,3)
    stops=near=0
    for a,b in low:
        seg=rpm[a:min(N,b+40)]
        if min(seg)<200:
            if any(r>600 for r in rpm[b+1:]): stops+=1   # restarted later; final key-off is ignored
        else: near+=1
    idle=[i for i in range(N) if clt[i]>160 and tps[i]<=closed and 650<rpm[i]<1100]
    tips=events([tdot[i]>60 and rpm[i]>900 for i in range(N)],t,1.5)
    lean=0
    for a,_ in tips:
        w=[afr[j] for j in range(a,N) if t[a]+.3<=t[j]<=t[a]+1.6]
        lean+= bool(w) and max(w)>=15
    return dict(minutes=round((t[-1]-t[0])/60,1), clt=f"{clt[0]:.0f}->{max(clt):.0f}F", stalls=stops, near_stalls=near,
        warm_idle_rpm=round(st.median(rpm[i] for i in idle)) if idle else None,
        warm_idle_afr=round(st.median(afr[i] for i in idle),1) if idle else None,
        warm_idle_s=round(len(idle)*(t[-1]-t[0])/N), tipins=len(tips), lean_tipins=lean)

if __name__=='__main__':
    for p in sys.argv[1:]: print(p.split('/')[-1], score(p))
