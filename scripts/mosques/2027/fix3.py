import json, math, datetime as dt, statistics as st
T=json.load(open('times.json')); D=T['data']
def mins(t): h,m=map(int,t.split(':')); return h*60+m
def fmt(v): v%=1440; return f'{v//60:02d}:{v%60:02d}'
def eot(d):
    n=d.timetuple().tm_yday; g=2*math.pi/365*(n-1)
    return 229.18*(0.000075+0.001868*math.cos(g)-0.032077*math.sin(g)-0.014615*math.cos(2*g)-0.040849*math.sin(2*g))
def tz(d): return 120 if dt.date(2027,3,28)<=d<dt.date(2027,10,31) else 60
days=sorted(D[0]); dd={d:dt.date.fromisoformat(d) for d in days}
BUG=set(['2027-03-28']+[f'2027-10-{x}' for x in range(25,31)])
log={}
for k in range(85):
    s=D[k]
    mid={d:(mins(s[d][1])+mins(s[d][4]))/2+eot(dd[d])-tz(dd[d]) for d in days}
    dh={d:mins(s[d][2])+eot(dd[d])-tz(dd[d]) for d in days}
    win=[d for d in days if d[5:7] in ('01','12')]
    bm=st.median(mid[d] for d in win); bd=st.median(dh[d] for d in win)
    ch=[]
    for d in days:
        e=round((mid[d]-bm)/60)
        ok = e and ((d in BUG and abs(mid[d]-bm-60*e)<12) or (abs(mid[d]-bm-60*e)<6 and abs(dh[d]-bd-60*e)<10))
        if ok:
            s[d]=[fmt(mins(x)-60*e) for x in s[d]]; ch.append((d,-60*e))
    log[k]=ch
for k,ch in log.items():
    ds=set(d for d,_ in ch)
    if ds!=BUG: print(k,len(ch),'jours corrigés; hors motif:',len(ds-BUG),'; motif manquant:',sorted(BUG-ds))
T['data']=D; T['hourfix']=log
json.dump(T,open('times_fixed.json','w'))
