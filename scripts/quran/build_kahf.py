# Génère kahf.js (sourate 18, Al-Kahf) et vérifie le texte contre deux autres sources.
# Texte affiché : Tanzil Uthmani avec signes de pause (tel que fourni par le paquet LaTeX « quran »
# de Javad Razavian, tex/qurantext-uthmani.def), sans modification.
# Vérifications : (1) Tanzil Uthmani sans signes de pause (paquet npm « quran » 0.0.9, base SQLite) ;
#                 (2) texte Uthmani du Complexe du Roi Fahd (QuranEnc, paquet npm « quran-json » 3.1.2).
# Usage : python3 scripts/quran/build_kahf.py JQ_DEF QURAN_DB QURANJSON_18 > kahf.js
import json, re, sqlite3, sys
jq_def, qdb, qj18 = sys.argv[1:4]
L = [l for l in open(jq_def, encoding='utf-8') if l.startswith('\\qt@newcmd\\qurantext@')]
pat = re.compile(r'^\\qt@newcmd\\qurantext@[ivxlcdm]+\{(.*)\\qt@no\{([٠-٩]+)\}\}\s*$')
rows = [pat.match(l) for l in L]
assert len(rows) == 6236 and all(rows)
ar2int = lambda s: int(''.join(str('٠١٢٣٤٥٦٧٨٩'.index(c)) for c in s))
basmala = rows[0].group(1)                    # 1:1
K = rows[2140:2250]                           # 18:1 → 18:110
assert [ar2int(m.group(2)) for m in K] == list(range(1, 111))
C = [m.group(1) for m in K]
assert C[0].startswith('\\basmalah ')
C[0] = C[0][len('\\basmalah '):]
assert all('\\' not in v and not re.search('[A-Za-z]', v) for v in C)
# (1) Tanzil sans signes de pause
B = [r[0] for r in sqlite3.connect(qdb).execute('select ar from ar where chapter=18 order by verse')]
assert len(B) == 110
B[0] = ' '.join(B[0].split(' ')[4:])         # la base met la basmala dans le verset 1
PAUSE = re.compile('[\u06D6-\u06DC\u06DE]')
n1 = lambda s: ' '.join(PAUSE.sub('', s.replace('\u0640', '').replace('\u0654', '\u0621')).split())
assert all(n1(C[i]) == n1(B[i]) for i in range(110)), 'Tanzil : différence'
# (2) Complexe du Roi Fahd : mêmes lettres et mêmes voyelles, aux conventions d'encodage près
A = [v['text'] for v in json.load(open(qj18))['verses']]
assert len(A) == 110
def mapA(s):
    s = s.replace('\u0652', '\uE000').replace('\u06E1', '\u0652').replace('\uE000', '\u06DF')
    s = s.replace('\u0657', '\u064B').replace('\u0656', '\u064D').replace('\u065E', '\u064C')
    # « لِأٓ » (hamza + madda) s'écrit « لِءَا » chez Tanzil : même lecture (versets 5 et 50)
    return s.replace('لِأٓ', 'لِءَا')
# iqlab : le Complexe écrit voyelle simple + ۢ, Tanzil écrit tanwin + ۢ
iq = lambda s: s.replace('\u064B\u06E2', '\u064E\u06E2').replace('\u064D\u06ED', '\u0650\u06ED').replace('\u064C\u06E2', '\u064F\u06E2')
n2 = lambda s: iq(' '.join(PAUSE.sub('', s.replace('\u0640', '').replace('\u0654', '\u0621').replace('\u064A', '\u0649')).split()))
bad = [i + 1 for i in range(110) if n2(mapA(A[i])) != n2(B[i])]
assert not bad, f'Complexe du Roi Fahd : versets différents {bad}'
out = {'surah': 18, 'name': 'Al-Kahf', 'fr': 'La Caverne', 'ar': 'الكهف', 'basmala': basmala, 'verses': C,
       'source': 'Texte coranique Uthmani (lecture Hafs) du projet Tanzil, tanzil.net',
       'check': 'Lettres et voyelles identiques au texte du Complexe du Roi Fahd (QuranEnc) pour les 110 versets'}
sys.stdout.write('/* Sourate Al-Kahf (18), texte Uthmani du projet Tanzil (tanzil.net), reproduit sans modification.\n'
                 '   Généré et vérifié par scripts/quran/build_kahf.py : ne pas modifier à la main. */\n'
                 'window.ISTIQAMA_KAHF=' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('ok : 110 versets vérifiés', file=sys.stderr)
