# Génère mosques.js (version 2) à partir des calendriers 2027 (85 mosquées, France et Suisse).
# Entrées : times_final.json (parse.py -> fix3.py -> final.py) et l'ancien mosques.js (1.3)
# pour les jours du 28 au 31/12/2026 et la mosquée DİTİB Fatih (absente des calendriers 2027).
# Encodage : chaque horaire = minutes depuis minuit sur 2 caractères (alphabet de 64 signes),
# 12 caractères par jour (Fajr, Chourouk, Dhuhr, Asr, Maghrib, Isha) ; Jumu'a : 4 caractères
# par vendredi (2 créneaux, '~~' = pas de créneau).
import json, sys, gzip, datetime as dt

SRC = sys.argv[1] if len(sys.argv) > 1 else 'scripts/mosques/2027/times_final.json.gz'
OLD = sys.argv[2] if len(sys.argv) > 2 else 'scripts/mosques/2027/mosques_1.3.js'
OUT = sys.argv[3] if len(sys.argv) > 3 else 'mosques.js'
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'

# k (ordre dans le PDF), id, nom, nom arabe (quand le calendrier ne donne que lui), ville, code postal, ville postale, rue, pays
M = [
 (0,'jasdebouffan','Mosquée Jas de Bouffan','','Aix-en-Provence','13100','Aix-en-Provence','510 avenue de Bagatelle','FR'),
 (1,'amberieu','Masjid Essalam','','Ambérieu-en-Bugey','01500','Ambérieu-en-Bugey','34 avenue Maréchal de Lattre de Tassigny','FR'),
 (2,'amiens','Mosquée El Feth Amiens','','Amiens','80000','Amiens','375 boulevard de Beauvillé','FR'),
 (3,'andrezieux','Mosquée Bayt Allah','بيت الله','Andrézieux-Bouthéon','42160','Andrézieux-Bouthéon','26 rue Édouard Branly','FR'),
 (4,'angers','Mosquée Abi Bakr As-Siddiq','مسجد أبي بكر الصديق','Angers','49100','Angers','58 boulevard du Doyenné','FR'),
 (5,'annecy','Mosquée Émir Abdelkader','الأمير عبد القادر','Annecy','74000','Annecy','22 rue des Alpins','FR'),
 (6,'annemasse','Mosquée Nour Annemasse','','Annemasse','74100','Annemasse','15 rue des Fontaines','FR'),
 (7,'belleville','Mosquée An-Nour','مسجد النور','Belleville-en-Beaujolais','69220','Belleville-en-Beaujolais','6 rue Pidancet','FR'),
 (8,'belley','Mosquée de Belley','مسجد بيلي','Belley','01300','Belley','52 rue de la Crose','FR'),
 (9,'bordeaux','Mosquée de Bordeaux','','Bordeaux','33800','Bordeaux','50 rue Jules Guesde','FR'),
 (10,'bourgenbresse','Mosquée Attaqwa','','Bourg-en-Bresse','01000','Bourg-en-Bresse','12 boulevard Édouard Herriot','FR'),
 (11,'bourgoinabubakr','Mosquée Abou Bakr Seddik','مسجد أبو بكر الصديق','Bourgoin-Jallieu','38300','Bourgoin-Jallieu','16 route de l’Isle-d’Abeau','FR'),
 (12,'brest','Mosquée As-Salam','','Brest','29200','Brest','25 rue du Commandant Groix','FR'),
 (13,'brignais','Masjid Abi Bakr','','Brignais','69530','Brignais','5 chemin du Gaud','FR'),
 (14,'bron','Mosquée de Bron','','Bron','69500','Bron','362 route de Genas','FR'),
 (15,'caluire','Mosquée Al Sakina','','Caluire-et-Cuire','69300','Caluire-et-Cuire','86 Grande Rue de Saint-Clair','FR'),
 (16,'chambery','Mosquée CICH','','Chambéry','73000','Chambéry','197 rue du Genevois','FR'),
 (17,'chassieu','Mosquée de Chassieu','','Chassieu','69680','Chassieu','60 rue de la République','FR'),
 (18,'clermont','Mosquée As-Salam','','Clermont-Ferrand','63100','Clermont-Ferrand','327 boulevard Étienne Clémentel','FR'),
 (19,'decines','Mosquée Ar-Rahman','','Décines-Charpieu','69150','Décines-Charpieu','9 rue de Sully','FR'),
 (20,'dijon','Masjid El Kheir','','Dijon','21000','Dijon','17 bis rue Charles Dumont','FR'),
 (21,'feurs','CIMG Feurs Mosquée Ayasofya','','Feurs','42110','Feurs','28 route de Valeille','FR'),
 (22,'feyzin','Mosquée As-Salam (Dar Essalem)','مسجد السلام','Feyzin','69320','Feyzin','5 chemin sous le Fort','FR'),
 (23,'firminy','Mosquée Sunna','','Firminy','42700','Firminy','15 rue Victor Hugo','FR'),
 (24,'geneve','Grande Mosquée de Genève (Fondation Culturelle Islamique)','','Genève','1209','Genève','34 chemin Colladon','CH'),
 (25,'givors','Mosquée de Givors','','Givors','69700','Givors','115 impasse Honoré Petitin','FR'),
 (26,'grenoble','Mosquée Ibn Badis','','Grenoble','38100','Grenoble','15 rue des Trembles','FR'),
 (27,'grigny','Mosquée Cheikh al-Islam Ibn Taymiyya','مسجد شيخ الإسلام ابن تيمية','Grigny','69520','Grigny','11 rue Pasteur','FR'),
 (28,'arbresle','Mosquée de L’Arbresle','','L’Arbresle','69210','L’Arbresle','33 bis rue Gabriel Péri','FR'),
 (29,'tourdupin','Mosquée de La Tour-du-Pin','','La Tour-du-Pin','38110','La Tour-du-Pin','105 rue d’Italie','FR'),
 (30,'verpilliere','Türk Kültür Derneği La Verpillière (Foyer culturel turc)','','La Verpillière','38290','La Verpillière','727 rue de la République','FR'),
 (31,'lausanne','Mosquée de Lausanne','','Lausanne','1006','Lausanne','Passage de Montriond 14','CH'),
 (32,'lehavre','Centre islamique du Havre','','Le Havre','76610','Le Havre','30 avenue du 8 Mai 1945','FR'),
 (33,'lemans','Mosquée As-Sunnah','','Le Mans','72100','Le Mans','227 rue de la Bertinière','FR'),
 (34,'pontbeauvoisin','Mosquée de Pont-de-Beauvoisin','','Pont-de-Beauvoisin','38480','Pont-de-Beauvoisin','3 place des Anciennes Casernes','FR'),
 (35,'lille','Grande Mosquée de Lille','','Lille','59000','Lille','59 rue de Marquillies','FR'),
 (36,'limoges','Grande Mosquée de Limoges','','Limoges','87100','Limoges','49 rue Émile Zola','FR'),
 (37,'gml','Grande Mosquée de Lyon','','Lyon 8e','69008','Lyon','146 boulevard Pinel','FR'),
 (38,'macon','Mosquée El Fath','مسجد الفتح','Mâcon','71000','Mâcon','152 rue Olivier de Serres','FR'),
 (39,'marseille','Grande Mosquée Ali Hacene-Blidi','','Marseille 3e','13003','Marseille','6 rue Jean Cristofol','FR'),
 (40,'meximieux','Mosquée Okba Ibn Nafaa','','Meximieux','01800','Meximieux','15 avenue du Docteur Boyer','FR'),
 (41,'meyzieu','Mosquée Al Mohsinine','','Meyzieu','69330','Meyzieu','131 rue de la République','FR'),
 (42,'miribel','Mosquée de Miribel','','Miribel','01700','Miribel','220 rue de la Paix','FR'),
 (43,'montbrison','Mosquée At-Tawba','','Montbrison','42600','Montbrison','10 rue de la Plagne','FR'),
 (44,'montluel','Mosquée ACTT de Montluel','','Montluel','01120','Montluel','42 rue Puits Pirollet','FR'),
 (45,'montpellier','Grande Mosquée Ibn Rochd','','Montpellier','34080','Montpellier','300 rue Émile Picard','FR'),
 (46,'mulhouse','Masjid Assalam Mulhouse','مسجد السلام','Mulhouse','68200','Mulhouse','39 rue de la 4e DMM','FR'),
 (47,'nantes','Grande Mosquée de Nantes','','Nantes','44000','Nantes','136 boulevard de Seattle','FR'),
 (48,'neuville','Mosquée Bilal','مسجد بلال','Neuville-sur-Saône','69250','Neuville-sur-Saône','10 avenue Auguste Wissel','FR'),
 (49,'nice','Mosquée Rahma Nice','','Nice','06300','Nice','28-30 avenue Général Saramito','FR'),
 (50,'nimes','Mosquée As-Salam','مسجد السلام','Nîmes','30900','Nîmes','7 place Jean Calvin','FR'),
 (51,'oullins','Mosquée d’Oullins','','Oullins-Pierre-Bénite','69600','Oullins-Pierre-Bénite','2 rue Baudin','FR'),
 (52,'paris','Grande Mosquée de Paris','','Paris 5e','75005','Paris','Place du Puits-de-l’Ermite','FR'),
 (53,'perpignan','Grande Mosquée de Perpignan','','Perpignan','66000','Perpignan','5001F ancien chemin de Rivesaltes','FR'),
 (54,'pontdecheruy','Mosquée de Pont-de-Chéruy','','Pont-de-Chéruy','38230','Pont-de-Chéruy','19 rue Grammont','FR'),
 (55,'reims','Grande Mosquée de Reims','','Reims','51100','Reims','7 chaussée Saint-Martin','FR'),
 (56,'rennes','Mosquée Attaqwa','','Rennes','35200','Rennes','17 boulevard du Portugal','FR'),
 (57,'rillieux','Mosquée As-Salam','مسجد السلام','Rillieux-la-Pape','69140','Rillieux-la-Pape','Montée de la Castellane','FR'),
 (58,'rivedegier','Mosquée Attawba','','Rive-de-Gier','42800','Rive-de-Gier','26 boulevard des Provinces','FR'),
 (59,'roanne','Grande Mosquée Nour','','Roanne','42300','Roanne','2 impasse Champromis','FR'),
 (60,'roussillon','Grande Mosquée de Roussillon','','Roussillon','38150','Roussillon','60 chemin des Ayencins','FR'),
 (61,'saintchamond','Grande Mosquée de Saint-Chamond','','Saint-Chamond','42400','Saint-Chamond','12 bis rue de Saint-Étienne','FR'),
 (62,'saintdenis','Mosquée Errahma','','Saint-Denis','93200','Saint-Denis','52 avenue Paul Vaillant-Couturier','FR'),
 (63,'saintetienne','Mosquée Al Fath Clapier','','Saint-Étienne','42000','Saint-Étienne','2 rue Calixte Ploton','FR'),
 (64,'ditibstfons','DİTİB Saint-Fons','','Saint-Fons','69190','Saint-Fons','80 boulevard Yves Farge','FR'),
 (65,'stgenislaval','Mosquée An-Nour','','Saint-Genis-Laval','69230','Saint-Genis-Laval','1 chemin des Platanes','FR'),
 (66,'stgenispouilly','Masjid de Saint-Genis-Pouilly','','Saint-Genis-Pouilly','01630','Saint-Genis-Pouilly','5 rue du Bordeau','FR'),
 (67,'stmarcellin','Masjid Billal (L’Espérance)','مسجد بلال','Saint-Marcellin','38160','Saint-Marcellin','6 rue Paul Berret','FR'),
 (68,'ennasr','Mosquée En-Nasr','','Saint-Priest','69800','Saint-Priest','21 rue des Lys','FR'),
 (69,'stramberti','Mosquée Iqraa','','Saint-Rambert-d’Albon','26140','Saint-Rambert-d’Albon','29 avenue de Lyon','FR'),
 (70,'strasbourg','Grande Mosquée de Strasbourg','','Strasbourg','67100','Strasbourg','6 rue Averroès','FR'),
 (71,'tarare','Mosquée An-Nour','مسجد النور','Tarare','69170','Tarare','10 rue Boucher de Perthes','FR'),
 (72,'thizy','Mosquée El-Fath Thizy','','Thizy-les-Bourgs','69240','Thizy-les-Bourgs','4 rue Saint-Roch','FR'),
 (73,'tignieu','DİTİB Yavuz Selim Camii','','Tignieu-Jameyzieu','38230','Tignieu-Jameyzieu','101 chemin de Passieu','FR'),
 (74,'toulon','Masjid Bayt Allah','','Toulon','83200','Toulon','Quai Jean Charcot, bât. 1C3, résidence Pontcarral','FR'),
 (75,'toulouse','Mosquée As-Salam','','Toulouse','31100','Toulouse','1 impasse de Londres','FR'),
 (76,'tours','Mosquée Al-Fath','','Tours','37000','Tours','15 rue Lobin','FR'),
 (77,'trevoux','Association Culturelle Turque de Trévoux','','Trévoux','01600','Trévoux','7 rue du Bois','FR'),
 (78,'valence','Grande Mosquée de Valence','','Valence','26000','Valence','Rue Beethoven','FR'),
 (79,'okba','Mosquée Okba','','Vaulx-en-Velin','69120','Vaulx-en-Velin','2 rue Lesire','FR'),
 (80,'forqane','Mosquée Al Forqane','','Vénissieux','69200','Vénissieux','2B chemin du Grand Chassagnon','FR'),
 (81,'vienne','Mosquée Hamza Ibn Abdelmouttalib','مسجد حمزة بن عبد المطلب','Vienne','38200','Vienne','6 rue Port de l’Écu','FR'),
 (82,'darassalam','Mosquée Dar Assalam','','Villefontaine','38090','Villefontaine','18 chemin de l’Aimant','FR'),
 (83,'villefranche','Mosquée Al-Houda','مسجد الهدى','Villefranche-sur-Saône','69400','Villefranche-sur-Saône','249 rue de la Quarantaine','FR'),
 (84,'villeurbanne','Mosquée Othmane','','Villeurbanne','69100','Villeurbanne','51 rue Octavie','FR'),
]
# Noms d'association (recherche seulement), lus dans le pied de page de chaque calendrier
ASSOC = {0:'AERI',1:'UCMA',2:'ACCMFP',3:'ACMA association cultuelle des musulmans d’Andrézieux-Bouthéon',4:'Association Musulmans Angers',5:'Le Nouvel Avenir',
 7:'ACCI',8:'Lieu de culte franco-marocain',9:'Fédération musulmane de Gironde',10:'Association des musulmans de l’Ain',12:'Rassemblement des musulmans de Brest',
 13:'Union des musulmans brignairots UMB',14:'Association cultuelle musulmane de Bron',15:'Les Amis de Saint-Clair',16:'CICH',18:'Cultures et Citoyenneté',
 19:'Association Lumière',21:'Milli Görüş',22:'Dar Essalem Feyzinoise',24:'Fondation Culturelle Islamique de Genève FCIG',25:'IQRA',26:'Association musulmane dauphinoise',
 27:'IQMA',28:'ACCA',29:'Association musulmane de la Tour du Pin',30:'Foyer culturel turc',32:'AMH Association des musulmans du Havre',33:'Association musulmane des bonnes œuvres',
 34:'Association du juste milieu',36:'AMLF',37:'GML',38:'ACIM Mosquée El Fath Mâcon',41:'Association cultuelle musulmane de Meyzieu',42:'Association interculturelle de Miribel',
 43:'Mosquée de Montbrison et de ses environs',44:'Association culturelle des travailleurs turcs de Montluel',45:'ACMIR',47:'Association islamique de l’Ouest de la France AIOF',
 49:'UMAM',51:'Association cultuelle d’orientation islamique',52:'Société des Habous et des Lieux saints de l’islam',53:'Collectif fraternité',55:'AMCIR',
 56:'Association des musulmans de Rennes',59:'ACAMR El Nour',60:'Association culturelle musulmane roussillonnaise',61:'Centre cultuel de Saint-Chamond',
 62:'Tabligh et Daoua il’Allah',63:'Comité de coordination islamo-français de la Loire',65:'MSG Musulmans saint-genois',67:'L’Espérance',68:'La paix pour tous',
 71:'Association cultuelle pour la connaissance de l’islam Ennour',72:'ACI Thizy',73:'Association franco-turque de Tignieu',74:'ACCP Pontcarral',
 75:'Association musulmane de Toulouse',76:'Communauté islamique d’Indre-et-Loire',78:'Le Discernement Al Fourquane',79:'CMVO',80:'Association Essalem',
 81:'Association Hamza',82:'Unicité',83:'Association d’orientation islamique El Houda',84:'ACI'}

def enc(t):
    h, m = map(int, t.split(':')); v = h * 60 + m
    return A[v >> 6] + A[v & 63]
def jenc(slots):
    s = [enc(x) for x in slots[:2]]
    return ''.join(s + ['~~'] * (2 - len(s)))
def dates(a, b):
    d = dt.date.fromisoformat(a); e = dt.date.fromisoformat(b)
    while d <= e:
        yield d.isoformat(); d += dt.timedelta(days=1)

T = json.load(gzip.open(SRC, 'rt') if SRC.endswith('.gz') else open(SRC))
s = open(OLD, encoding='utf-8').read()
old = json.loads(s[s.index('{'):s.rindex('}') + 1])
OLDM = {m['id']: m for m in old['list']}
assert len(M) == 85 and len({x[1] for x in M}) == 85 and sorted(x[0] for x in M) == list(range(85))

def entry(id, name, ar, city, cp, pc, street, cc, days, jum, frm, until, assoc=''):
    t = ''.join(''.join(enc(x) for x in days[d]) for d in dates(frm, until))
    j = ''.join(jenc(jum.get(d, [])) for d in dates(frm, until) if dt.date.fromisoformat(d).weekday() == 4)
    e = {'id': id, 'name': name, 'city': city, 'cp': cp, 'addr': f"{street}, {cp} {pc}{', Suisse' if cc == 'CH' else ''}",
         'cc': cc, 'from': frm, 'until': until, 't': t, 'j': j}
    if ar: e['ar'] = ar
    if assoc: e['as'] = assoc
    return e

out = []
for k, id, name, ar, city, cp, pc, street, cc in M:
    days = dict(T['data'][k]); jum = {d: v for d, v in T['jumua'][k].items()}
    frm = '2027-01-01'
    if id in OLDM:  # mosquées déjà présentes en 1.3 : on garde les 4 derniers jours de 2026
        for d in dates('2026-12-28', '2026-12-31'): days[d] = OLDM[id]['days'][d]
        frm = '2026-12-28'
    assert all(d in days for d in dates(frm, '2027-12-31'))
    out.append(entry(id, name, ar, city, cp, pc, street, cc, days, jum, frm, '2027-12-31', ASSOC.get(k, '')))
# DİTİB Fatih (Bourgoin-Jallieu) : pas dans les calendriers 2027, on garde ses horaires 1.3 jusqu'au 31/01/2027
o = OLDM['ditib']
dj = {d: o['jumua'] for d in o['days'] if dt.date.fromisoformat(d).weekday() == 4}
out.append(entry('ditib', o['name'], '', 'Bourgoin-Jallieu', '38300', 'Bourgoin-Jallieu', '27 rue Pasteur', 'FR', o['days'], dj, '2026-12-28', '2027-01-31'))

out.sort(key=lambda m: (m['cc'] != 'FR', int(m['cp']), m['name']))
data = {'v': 2, 'alphabet': A, 'source': 'Calendriers annuels de prière 2027 publiés par chaque mosquée', 'list': out}
js = ('/* Horaires de prière de 86 mosquées (France et Suisse), calendriers annuels 2027 publiés par chaque mosquée.\n'
      '   Généré par scripts/mosques/2027/build2027.py : ne pas modifier à la main.\n'
      '   t : 12 caractères par jour depuis « from » (Fajr, Chourouk, Dhuhr, Asr, Maghrib, Isha ; minutes sur 2 caractères).\n'
      '   j : 4 caractères par vendredi (deux créneaux de Jumu’a, « ~~ » = aucun). */\n'
      'window.ISTIQAMA_MOSQUES=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
open(OUT, 'w', encoding='utf-8').write(js)
print(OUT, len(js.encode('utf-8')) // 1024, 'Ko,', len(out), 'mosquées')
