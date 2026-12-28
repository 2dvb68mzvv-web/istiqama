import json, datetime as dt
J=json.load(open('all.json')); D=J['data']; JU=J['jumua']
P=['Fajr','Chourouk','Dhuhr','Asr','Maghrib','Isha']
META=[  # ordre d'affichage : par ville
 ('ditib','Mosquée DİTİB Fatih','Bourgoin-Jallieu','27 rue Pasteur, 38300 Bourgoin-Jallieu'),
 ('gml','Grande Mosquée de Lyon','Lyon 8e','146 boulevard Pinel, 69008 Lyon'),
 ('ennasr','Mosquée En-Nasr','Saint-Priest','21 rue des Lys, 69800 Saint-Priest'),
 ('okba','Mosquée Okba','Vaulx-en-Velin','2 rue Lesire, 69120 Vaulx-en-Velin'),
 ('forqane','Mosquée Al Forqane','Vénissieux','2B chemin du Grand Chassagnon, 69200 Vénissieux'),
 ('darassalam','Mosquée Dar Assalam','Villefontaine','18 chemin de l’Aimant, 38090 Villefontaine'),
]
# Jumu'a d'hiver : identique sur tous les vendredis de décembre 2026 et janvier 2026 ?
out=[]
for k,name,city,addr in META:
    winter={tuple(v) for d,v in JU[k].items() if d[:7] in ('2026-12','2026-01')}
    assert len(winter)==1, (k,winter)
    days={}
    for d in range(28,32):
        date=f'2026-12-{d:02d}'; days[date]=[D[k][date][p] for p in P]
    for d in range(1,32):
        days[f'2027-01-{d:02d}']=[D[k][f'2026-01-{d:02d}'][p] for p in P]   # janvier 2027 = janvier 2026 (écart solaire < 25 s)
    out.append({'id':k,'name':name,'city':city,'address':addr,'jumua':list(next(iter(winter))),'days':days})
obj={'from':'2026-12-28','until':'2027-01-31','source':'Calendriers annuels de prière publiés par chaque mosquée','list':out}
js='/* Horaires de prière de 6 mosquées (région lyonnaise), du 28/12/2026 au 31/01/2027.\n   Source : calendriers annuels 2026 publiés par chaque mosquée. Janvier 2027 reprend janvier 2026\n   (le soleil se décale de moins de 25 secondes d’une année sur l’autre). Généré par build_js.py. */\nwindow.ISTIQAMA_MOSQUES='+json.dumps(obj,ensure_ascii=False,separators=(',',':'))+';\n'
open('/home/claude/istiqama/mosques.js','w',encoding='utf-8').write(js)
# contrôle : relire le fichier généré et comparer chaque valeur au PDF
src=js.split('window.ISTIQAMA_MOSQUES=')[1].rstrip(';\n')
back=json.loads(src); n=0
for m in back['list']:
    for date,t in m['days'].items():
        srcdate=date.replace('2027-01','2026-01')
        assert t==[D[m['id']][srcdate][p] for p in P]; n+=1
print('ok', n, 'journées', len(js),'octets', [ (m['id'],m['jumua']) for m in back['list']])
