import re, json, datetime as dt
txt=open('cal.txt',encoding='utf-8').read()
pages=txt.split('\f')[:1020]
P=['Fajr','Chourouk','Dhuhr','Asr','Maghrib','Isha']
row=re.compile(r'^(\d{2})-(\d{2})-(2027)\s+(.*)$')
data=[{} for _ in range(85)]; jum=[{} for _ in range(85)]; imsak=[False]*85; problems=[]
for i,pg in enumerate(pages):
    k=i//12; mon=f'{i%12+1:02d}'
    has_imsak='Imsak' in pg
    if has_imsak: imsak[k]=True
    for line in pg.splitlines():
        m=row.match(line.strip())
        if not m: continue
        d,mo,y,rest=m.groups()
        if mo!=mon: continue
        times=re.findall(r'\b(\d{2}:\d{2})(?::\d{2})?\b',rest)
        n=7 if has_imsak else 6
        if len(times)<n: problems.append(('court',k,line.strip()[:100])); continue
        main=times[-n:]; jt=times[:-n]
        if has_imsak: main=main[1:]
        date=f'{y}-{mo}-{d}'
        if date in data[k]: problems.append(('doublon',k,date))
        data[k][date]=main
        if 'jumua' in rest.lower(): jum[k][date]=jt
json.dump({'data':data,'jumua':jum,'imsak':imsak},open('times.json','w'))
counts=[len(x) for x in data]
print('jours par mosquée: min',min(counts),'max',max(counts),'| imsak:',[k for k in range(85) if imsak[k]])
print('problèmes',len(problems)); [print(p) for p in problems[:10]]
