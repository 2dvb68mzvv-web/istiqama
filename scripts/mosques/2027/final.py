import json, datetime as dt, statistics as st
T=json.load(open('times_fixed.json')); D=T['data']; RAW=json.load(open('times.json'))['data']
def mins(t): h,m=map(int,t.split(':')); return h*60+m
def fmt(v): v=round(v)%1440; return f'{v//60:02d}:{v%60:02d}'
def lin(xs,ys,x):
    mx=sum(xs)/len(xs); my=sum(ys)/len(ys)
    b=sum((a-mx)*(c-my) for a,c in zip(xs,ys))/sum((a-mx)**2 for a in xs); return my+b*(x-mx)
days=sorted(D[0]); idx={d:i for i,d in enumerate(days)}
N=['Fajr','Chourouk','Dhuhr','Asr','Maghrib','Isha']
changes=[]
def setv(k,d,p,v,why):
    old=D[k][d][p]; new=fmt(v)
    if old!=new: D[k][d][p]=new; changes.append((k,d,N[p],RAW[k][d][p],new,why))
def val(k,d,p):
    v=mins(D[k][d][p])
    if p==5 and v<240: v+=1440
    return v
typos=[(2,'2027-08-02',0),(14,'2027-12-02',1),(14,'2027-12-03',1),(14,'2027-12-11',1),(20,'2027-06-06',5),(34,'2027-04-01',1),
       (76,'2027-09-29',1),(76,'2027-06-24',1),(8,'2027-09-26',1),(13,'2027-09-28',4),(13,'2027-08-10',5),(20,'2027-03-17',1),
       (20,'2027-04-16',1),(37,'2027-04-13',1),(42,'2027-04-13',1),(68,'2027-04-13',1),(80,'2027-04-13',1),(46,'2027-08-15',1),
       (78,'2027-04-08',1),(78,'2027-04-09',1),(22,'2027-09-19',4),(37,'2027-09-19',4),(42,'2027-09-19',4),(68,'2027-09-19',4),(80,'2027-09-19',4),(76,'2027-11-15',1)]
bad={(k,d,p) for k,d,p in typos}
for k,d,p in typos:
    i=idx[d]; a=i-1
    while (k,days[a],p) in bad: a-=1
    b=i+1
    while (k,days[b],p) in bad: b+=1
    interp=val(k,days[a],p)+(val(k,days[b],p)-val(k,days[a],p))*(i-a)/(b-a)
    v=val(k,d,p); dev=v-interp; h=round(dev/60)
    if h and abs(dev-60*h)<=2.5: setv(k,d,p,v-60*h,f'faute de frappe ({"+" if h>0 else "−"}{abs(h)} h)')
    else: setv(k,d,p,interp,'faute de frappe (valeur isolée)')
OCT=[f'2027-10-{x}' for x in range(25,31)]
segs=[(['2027-03-28'],[f'2027-03-{x}' for x in range(23,28)],[f'2027-03-{x}' for x in range(29,32)]+[f'2027-04-0{x}' for x in range(1,5)]),
      (OCT,[f'2027-11-0{x}' for x in range(1,6)],[f'2027-10-{x}' for x in range(18,25)])]
for k in range(85):
    if k==54: continue
    for bug,winter,summer in segs:
        xs=[idx[d] for d in summer]
        for p in range(6):
            ys=[val(k,d,p) for d in summer]
            wv=[RAW[k][d][p] for d in winter]
            fixed=len(set(wv))==1
            for d in bug:
                ext=lin(xs,ys,idx[d])
                if fixed and RAW[k][d][p]==wv[0] and abs(val(k,d,p)-ext)>3.5: setv(k,d,p,ext,'valeur fixe d\'hiver un jour d\'heure d\'été')
                elif abs(val(k,d,p)-ext)>3.5: setv(k,d,p,ext,'faute de frappe (jour d\'heure d\'été)')
T['data']=D; T['changes']=changes
json.dump(T,open('times_final.json','w'))
from collections import Counter
print(Counter(c[5] for c in changes))
for c in changes:
    if 'fixe' not in c[5] or c[0] in (11,): print(c)
