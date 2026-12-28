import pymupdf as fitz, re, json
doc=fitz.open('cal2027.pdf')
mosq=[]
for k in range(85):
    names=set(); foots=[]; months=[]
    for pi in range(12*k,12*k+12):
        page=doc[pi]; lines=[]
        for b in page.get_text('dict')['blocks']:
            if b['type']!=0: continue
            for l in b['lines']:
                t=''.join(s['text'] for s in l['spans']).strip()
                if t: lines.append((l['bbox'][1],l['bbox'][0],t,l['spans'][0]['font']))
        hd=[t for y,x,t,f in lines if 52<y<75 and 'Bold' in f and t not in ('2027',)]
        if hd: names.add(' '.join(hd))
        mo=[t for y,x,t,f in lines if 30<y<40 and re.fullmatch(r'\d{2}',t)]
        months.append(mo[0] if mo else '?')
        last=max(y for y,x,t,f in lines if re.match(r'\d{2}-\d{2}-2027',t))
        ft=[t for y,x,t,f in sorted(lines) if y>last+8]
        if pi==12*k: foots=ft
    mosq.append({'k':k,'names':sorted(names),'months':''.join(m[-1] if m!='?' else '?' for m in months),'monthsok':months==[f'{i:02d}' for i in range(1,13)],'foot':foots})
json.dump(mosq,open('mosq_meta.json','w'),ensure_ascii=False,indent=0)
bad=[m['k'] for m in mosq if not m['monthsok']]
print('blocs avec mois non 01..12 :',bad)
for m in mosq: print(m['k'], '|', m['names'], '|', (m['foot'][0] if m['foot'] else '')[:120])
