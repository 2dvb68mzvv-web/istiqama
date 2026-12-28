import json, math, datetime as dt, statistics as st
T=json.load(open('times.json')); D=T['data']
def mins(t):
    h,m=map(int,t.split(':')); return h*60+m
def eot(d):  # equation of time, minutes (NOAA approx)
    n=d.timetuple().tm_yday; g=2*math.pi/365*(n-1)
    return 229.18*(0.000075+0.001868*math.cos(g)-0.032077*math.sin(g)-0.014615*math.cos(2*g)-0.040849*math.sin(2*g))
def tz(d): return 120 if dt.date(2027,3,28)<=d<dt.date(2027,10,31) else 60
days=sorted(D[0]); out=[]
for k in range(85):
    s=D[k]; flags=[]
    # 1. ordre (Isha peut passer minuit)
    for d in days:
        v=[mins(x) for x in s[d]]
        if v[5]<v[4]: v[5]+=1440
        if not all(v[i]<v[i+1] for i in range(5)): flags.append(('ordre',d,s[d]))
    # 2. résidus midi solaire (Dhuhr et milieu lever/coucher)
    rd=[];rm=[]
    for d in days:
        dd=dt.date.fromisoformat(d); v=[mins(x) for x in s[d]]
        rd.append(v[2]+eot(dd)-tz(dd)); rm.append((v[1]+v[4])/2+eot(dd)-tz(dd))
    md=st.median(rd); mm=st.median(rm)
    for i,d in enumerate(days):
        if abs(rd[i]-md)>3.5: flags.append(('dhuhr',d,round(rd[i]-md,1),s[d]))
        if abs(rm[i]-mm)>3.5: flags.append(('lever/coucher',d,round(rm[i]-mm,1),s[d]))
    # 3. sauts jour à jour (hors changements d'heure)
    for i in range(1,len(days)):
        d=days[i]; dst=d in ('2027-03-28','2027-10-31')
        for p in range(6):
            a=mins(s[days[i-1]][p]); b=mins(s[d][p]); diff=(b-a+720)%1440-720
            if dst: diff-= 60 if d=='2027-03-28' else -60
            lim = 6 if p in (0,5) else 4
            if abs(diff)>lim: flags.append(('saut',d,['Fajr','Chourouk','Dhuhr','Asr','Maghrib','Isha'][p],diff))
    out.append((k,round(md,1),round(mm,1),flags))
json.dump(out,open('verify.json','w'),ensure_ascii=False)
for k,md,mm,f in out:
    if f: print(k,'midi',md,mm,'|',len(f),'alertes', f[:4])
print('mosquées sans alerte:',sum(1 for o in out if not o[3]),'/85')
