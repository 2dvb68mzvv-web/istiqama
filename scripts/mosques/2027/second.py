import pymupdf as fitz, re, json
doc=fitz.open('cal2027.pdf')
T=json.load(open('times.json')); D=T['data']; J=T['jumua']
tre=re.compile(r'^\d{2}:\d{2}$'); dre=re.compile(r'^(\d{2})-(\d{2})-2027$')
diff=0; rows=0; jd=0
for i in range(1020):
    k=i//12; mon=f'{i%12+1:02d}'; page=doc[i]
    words=page.get_text('words')
    lines={}
    for w in words:
        key=round((w[1]+w[3])/2)
        lines.setdefault(key,[]).append(w)
    keys=sorted(lines)
    # fusionner les lignes proches (±2pt)
    merged=[]; 
    for y in keys:
        if merged and y-merged[-1][0]<=2: merged[-1][1].extend(lines[y])
        else: merged.append([y,list(lines[y])])
    for y,ws in merged:
        ws.sort(key=lambda w:w[0])
        dm=[w for w in ws if dre.match(w[4])]
        if not dm: continue
        m=dre.match(dm[0][4]); 
        if m.group(2)!=mon: continue
        date=f'2027-{m.group(2)}-{m.group(1)}'
        ts=[w[4] for w in ws if tre.match(w[4])]
        n=7 if T['imsak'][k] else 6
        main=ts[-n:]; 
        if T['imsak'][k]: main=main[1:]
        rows+=1
        if main!=D[k].get(date): diff+=1; print('diff',k,date,main,D[k].get(date))
        jt=ts[:-n]
        if date in J[k] and jt!=J[k][date]: jd+=1; print('jumua diff',k,date,jt,J[k][date])
print('lignes',rows,'différences',diff,'jumua diff',jd)
