import json, datetime as dt, statistics as st
T=json.load(open('times_fixed.json')); D=T['data']
def mins(t): h,m=map(int,t.split(':')); return h*60+m
def tz(d): return 120 if dt.date(2027,3,28)<=d<dt.date(2027,10,31) else 60
days=sorted(D[0]); N=['Fajr','Chourouk','Dhuhr','Asr','Maghrib','Isha']
found=[]
for k in range(85):
    s=D[k]
    for p in range(6):
        u=[]
        for d in days:
            v=mins(s[d][p])-tz(dt.date.fromisoformat(d))
            if p==5 and v<6*60-120: v+=1440
            u.append(v)
        for i,d in enumerate(days):
            nb=[u[j] for j in range(max(0,i-3),min(len(u),i+4)) if j!=i]
            dev=u[i]-st.median(nb)
            if abs(dev)>5: found.append((k,d,N[p],round(dev),s[d][p]))
print(len(found),'écarts')
from collections import defaultdict
by=defaultdict(list)
for f in found: by[f[0]].append(f[1:])
for k,v in by.items(): print(k,v[:12], '…' if len(v)>12 else '')
