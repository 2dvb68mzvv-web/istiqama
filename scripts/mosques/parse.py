import re, json
txt=open('/home/claude/mosques/cal.txt',encoding='utf-8').read()
pages=txt.split('\f')
MOSQ=[('ditib','DİTİB FATIH'),('darassalam','Dar Assalam'),('okba','Mosquée Okba'),('forqane','Al Forqane'),('gml','Grande mosquée de Lyon'),('ennasr','EN-NASR')]
P=['Fajr','Chourouk','Dhuhr','Asr','Maghrib','Isha']
data={}; jumua={}; imsak_diff=[]; problems=[]
row=re.compile(r'^(\d{2})-(\d{2})-(\d{4})\s+(.*)$')
for pi,pg in enumerate(pages):
    if not pg.strip(): continue
    key=next((k for k,l in MOSQ if l.lower() in pg.lower()),None)
    mon=next((ln.strip() for ln in pg.splitlines()[:6] if re.fullmatch(r'\s*(0[1-9]|1[0-2])\s*',ln)),None)
    if not key or not mon: problems.append(('page',pi,key,mon)); continue
    for line in pg.splitlines():
        m=row.match(line.strip())
        if not m: continue
        d,mo,y,rest=m.groups()
        if mo!=mon: continue            # ligne d'aperçu du mois suivant
        times=re.findall(r'\b(\d{2}:\d{2})(?::\d{2})?\b',rest)
        n=7 if key=='ditib' else 6
        if len(times)<n: problems.append((key,line)); continue
        main=times[-n:]; jt=times[:-n]
        if 'jumua' in rest.lower() and not jt: problems.append(('jumua?',key,line))
        if key=='ditib':
            if main[0]!=main[1]: imsak_diff.append((f'{y}-{mo}-{d}',main[0],main[1]))
            main=main[1:]
        date=f'{y}-{mo}-{d}'
        if date in data.get(key,{}): problems.append(('dup',key,date))
        data.setdefault(key,{})[date]=dict(zip(P,main))
        if jt: jumua.setdefault(key,{})[date]=jt
json.dump({'data':data,'jumua':jumua},open('/home/claude/mosques/all.json','w'))
print({k:len(v) for k,v in data.items()})
print('jumua per mosque',{k:sorted({tuple(x) for x in v.values()}) for k,v in jumua.items()})
print('imsak!=fajr',imsak_diff[:5])
print('problems',problems[:10])
