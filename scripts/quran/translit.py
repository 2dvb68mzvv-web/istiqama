# Phonétique d'Istiqama : translittération « à la française », même style que les adhkar
# (â î û voyelles longues ; ḥ ṣ ḍ ṭ ẓ emphatiques ; ‘ = ‘ayn ; ’ = hamza ; sh kh gh th dh ;
# liaisons avec trait d'union : mina-sh-shayṭâni, qâlu-ttakhadha-llâhu).
# Elle est calculée à partir du texte Uthmani de Tanzil, qui note toute la prononciation :
# lettres muettes (۟ ۠), alif de liaison (ٱ), voyelles longues (ٰ ۥ ۦ), tanwin, shadda.
# Lecture : on marque la pause (forme de waqf) aux signes ۖ ۗ ۚ (virgule) et en fin de verset ;
# ailleurs les mots sont liés.
import re

CONS = {'ب': 'b', 'ت': 't', 'ث': 'th', 'ج': 'j', 'ح': 'ḥ', 'خ': 'kh', 'د': 'd', 'ذ': 'dh', 'ر': 'r',
        'ز': 'z', 'س': 's', 'ش': 'sh', 'ص': 'ṣ', 'ض': 'ḍ', 'ط': 'ṭ', 'ظ': 'ẓ', 'ع': '‘', 'غ': 'gh',
        'ف': 'f', 'ق': 'q', 'ك': 'k', 'ل': 'l', 'م': 'm', 'ن': 'n', 'ه': 'h', 'ة': 't', 'و': 'w',
        'ي': 'y', 'ى': 'y'}
HAMZAS = set('ءأإؤئ')
SUN = set('تثدذرزسشصضطظلن')
FATHA, KASRA, DAMMA = '\u064E', '\u0650', '\u064F'
FATHATAN, DAMMATAN, KASRATAN = '\u064B', '\u064C', '\u064D'
SHADDA, SUKUN, DAGGER, MADDA, HAMZA_ABOVE = '\u0651', '\u0652', '\u0670', '\u0653', '\u0654'
SIL_ALWAYS, SIL_WASL = '\u06DF', '\u06E0'      # ۟ toujours muette ; ۠ muette en liaison, lue à la pause
SMALL_W, SMALL_Y = '\u06E5', '\u06E6'
IGNORE = {MADDA, '\u06E2', '\u06ED'}            # madd, iqlab : non notés
STOP = set('\u06D6\u06D7\u06DA\u06D8')          # ۖ ۗ ۚ ۘ : pause → virgule
NOSTOP = set('\u06D9\u06DB\u06DC')              # ۙ ۛ ۜ : pas de pause notée
MARKS = {FATHA, KASRA, DAMMA, FATHATAN, DAMMATAN, KASRATAN, SHADDA, SUKUN, DAGGER, HAMZA_ABOVE,
         SIL_ALWAYS, SIL_WASL} | IGNORE
BASES = set(CONS) | HAMZAS | {'ا', 'ٱ', 'آ', 'ـ', SMALL_W, SMALL_Y}
LONG = {'a': 'â', 'i': 'î', 'u': 'û'}
SHORT = {'â': 'a', 'î': 'i', 'û': 'u'}


def units(word):
    out = []
    for ch in word:
        if ch in BASES:
            out.append([ch, set()])
        elif ch in MARKS:
            if not out:
                raise ValueError('signe sans lettre : ' + word)
            out[-1][1].add(ch)
        else:
            raise ValueError(f'caractère inconnu U+{ord(ch):04X} dans {word}')
    return out


def short_vowel(mk):
    if DAGGER in mk: return 'â'
    if FATHA in mk: return 'a'
    if KASRA in mk: return 'i'
    if DAMMA in mk: return 'u'
    if FATHATAN in mk: return 'an'
    if KASRATAN in mk: return 'in'
    if DAMMATAN in mk: return 'un'
    return ''


def to_pause(U):
    """Applique la forme de pause (waqf) au mot, sur le texte arabe."""
    U = [[c, set(m)] for c, m in U]
    # dernière unité prononcée
    k = len(U) - 1
    while k >= 0 and (SIL_ALWAYS in U[k][1]):
        k -= 1
    if k < 0: return U
    c, m = U[k]
    if c == 'ا' and SIL_WASL in m:                 # أَنَا۠ → anâ
        m.discard(SIL_WASL); return U
    if c in (SMALL_W, SMALL_Y) and k > 0 and U[k - 1][0] == 'ه':   # -hû / -hî → -h
        del U[k]; U[k - 1][1] -= {FATHA, KASRA, DAMMA}; return U
    if c in ('ا', 'ى') and not (m - IGNORE) and k > 0 and FATHATAN in U[k - 1][1]:   # -an + alif → -â
        U[k - 1][1].discard(FATHATAN); U[k - 1][1].add(FATHA); return U
    if c == 'ة':
        m -= {FATHA, KASRA, DAMMA, FATHATAN, KASRATAN, DAMMATAN}
        U[k][0] = 'ه'; m.add(SUKUN); return U
    if FATHATAN in m:                              # ءً final sans alif → â
        m.discard(FATHATAN); m.add(FATHA); U.insert(k + 1, ['ا', set()]); return U
    if m & {FATHA, KASRA, DAMMA, KASRATAN, DAMMATAN} and DAGGER not in m:
        m -= {FATHA, KASRA, DAMMA, KASRATAN, DAMMATAN}
        m.add(SUKUN)
    return U


def word_latin(word, initial, pause):
    """Translittère un mot. Renvoie (texte, commence_par_une_liaison)."""
    U = units(word)
    if pause:
        U = to_pause(U)
    res = ''
    wasl = False
    n = len(U)
    prev_article_lam = False
    for i, (ch, mk) in enumerate(U):
        nxt = U[i + 1] if i + 1 < n else None
        if SIL_ALWAYS in mk or SIL_WASL in mk:
            continue
        if ch == 'ٱ':
            art = nxt is not None and nxt[0] == 'ل'
            if res:                                # ٱ au milieu du mot (après wa-, fa-, bi-…)
                res += '-'
            elif initial:                          # début de phrase : la voyelle se prononce
                if art:
                    res += 'a'
                else:
                    third = U[i + 2][1] if i + 2 < n else set()
                    res += 'u' if DAMMA in third else 'i'
            else:
                wasl = True
            continue
        if ch == 'ل' and not (mk - IGNORE) and nxt is not None and SHADDA in nxt[1]:
            prev_article_lam = True                # lam de l'article assimilé (ash-shams, alladhî)
            continue
        if (ch == 'ل' and SUKUN in mk and i > 0 and
                (U[i - 1][0] == 'ٱ' or (i == 1 and U[0][0] == 'ل' and KASRA in U[0][1]))):
            res += ('-' if res not in ('', 'a') and not res.endswith('-') else '') + 'l-'   # al-kitâbu, li-l-kâfirîna
            continue
        if ch == 'ـ':
            if DAGGER in mk:
                res = res[:-1] + 'â' if res.endswith('a') else res + 'â'
            elif HAMZA_ABOVE in mk:
                sep = '-' if re.fullmatch('(wa|fa|bi|li|ka|la)', res) else ('' if not res or res.endswith('-') else '’')
                res += sep + short_vowel(mk)
            continue
        if ch == SMALL_W:
            if res.endswith('u'): res = res[:-1] + 'û'
            continue
        if ch == SMALL_Y:
            if res.endswith('i'): res = res[:-1] + 'î'
            continue
        if ch == 'آ':
            res += ('’' if res else '') + 'â'
            continue
        if ch == 'ا':
            if HAMZA_ABOVE in mk:                  # rare : hamza posée sur alif
                res += ('’' if res else '') + short_vowel(mk); continue
            if res.endswith('an') and i > 0 and FATHATAN in U[i - 1][1]:
                continue                           # alif de tanwin : muet
            if res.endswith('a'): res = res[:-1] + 'â'
            elif not res: res = 'a'
            continue
        vowel = short_vowel(mk)
        if ch in ('ى', 'ي', 'و') and not vowel and SHADDA not in mk and SUKUN not in mk:
            if ch == 'و':
                if res.endswith('u'): res = res[:-1] + 'û'
                elif res.endswith('û'): pass
                else: res += 'w'
            elif res.endswith('an') and i > 0 and FATHATAN in U[i - 1][1]:
                pass                               # هُدٗى : ى de tanwin, muet
            else:
                if res.endswith('i'): res = res[:-1] + 'î'
                elif res.endswith('a'): res = res[:-1] + 'â'
                elif res.endswith(('â', 'î')): pass
                else: res += 'y'
            continue
        if ch in ('ى', 'و') and DAGGER in mk and not (mk & {FATHA, KASRA, DAMMA}):   # عَلَىٰ, ٱلۡحَيَوٰةِ
            res = res[:-1] + 'â' if res.endswith('a') else res + 'â'
            continue
        # consonne (ou hamza)
        if ch in HAMZAS:
            if HAMZA_ABOVE in mk: pass
            c = '’'
            if not res or res.endswith('-'):
                c = ''                             # hamza initiale (ou après l'article) : non notée
            elif re.fullmatch('(wa|fa|bi|li|ka|la)', res) and vowel and i == 1:
                c = '-'                            # fa-innahu, bi-ayyi, la-ajran
        else:
            c = CONS[ch]
        if ch == 'ة': c = 't'
        if ch == 'ى': c = 'y'
        after_wasl = i > 0 and U[i - 1][0] == 'ٱ'
        idgham = (i > 0 and U[i - 1][0] in CONS and U[i - 1][0] not in 'وي'
                  and not (U[i - 1][1] - IGNORE) and not prev_article_lam)
        dbl = SHADDA in mk and bool(res or prev_article_lam or after_wasl) and not idgham
        if dbl:
            if prev_article_lam and ch != 'ل':
                if res and not res.endswith('-'): res += '-'
                res += c + '-' + c                 # mina-sh-shayṭâni, li-n-nâsi
            else:
                res += c + c                       # alladhî, ittakhadha
        else:
            res += c
        # Allah : llâh
        if (ch == 'ل' and SHADDA in mk and FATHA in mk and nxt is not None and nxt[0] == 'ه'
                and i > 0 and U[i - 1][0] == 'ل'):
            vowel = 'â'
        res += vowel
        prev_article_lam = False
    return res, wasl


def split_words(verse, ref_tokens=None):
    """Découpe le verset en mots ; sépare « wa » et « yâ » quand la référence les sépare."""
    toks = verse.split()
    words = []          # [arabe, pause_après, préfixe séparé ?]
    for t in toks:
        if all(ch in STOP | NOSTOP for ch in t):
            if any(ch in STOP for ch in t) and words:
                words[-1][1] = True
            continue
        stop = any(ch in STOP for ch in t)
        core = ''.join(ch for ch in t if ch not in STOP | NOSTOP)
        words.append([core, stop])
    if ref_tokens is None:
        return [(w, s, None) for w, s in words]
    out, j = [], 0
    for w, s in words:
        r = ref_tokens[j].lower() if j < len(ref_tokens) else ''
        rest_u = (units(w[2:]) if w.startswith('وَ') and len(w) > 2 and w[2] in BASES
                  and not word_latin(w[2:], False, False)[0].startswith('liyy') else None)   # walî : w de la racine
        if rest_u and r == 'wa' and (short_vowel(rest_u[0][1]) or rest_u[0][0] in HAMZAS | {'ٱ', 'آ'}):
            out.append(('wa', False, 'prefix')); out.append((w[2:], s, None)); j += 2
        elif w.startswith('يَـٰ') and r == 'ya' and len(w) > 4:
            out.append(('yâ', False, 'prefix')); out.append((w[4:], s, None)); j += 2
        elif (w.startswith('فَ') and r == 'fa') or (w.startswith('وَ') and r == 'wa'):
            out.append((w, s, None)); j += 2
        else:
            out.append((w, s, None)); j += 1
    if j != len(ref_tokens):
        raise ValueError(f'alignement impossible ({j} / {len(ref_tokens)})')
    return out


def verse_latin(verse, ref_tokens=None):
    words = split_words(verse, ref_tokens)
    parts = []          # [texte, séparateur]
    initial = True
    for k, (w, stop, kind) in enumerate(words):
        last = k == len(words) - 1
        if kind == 'prefix':
            txt, wasl = w, False
        else:
            txt, wasl = word_latin(w, initial, pause=stop or last)
        if wasl and parts:
            p = parts[-1][0]
            if p[-1:] in SHORT: p = p[:-1] + SHORT[p[-1]]
            elif re.search('(an|in|un)$', p): p += 'i'
            parts[-1][0] = p
            parts.append([txt, '-'])
        else:
            parts.append([txt, ' '])
        if stop and not last:
            parts[-1][0] += ','
        initial = stop
    s = ''.join((sep if k else '') + t for k, (t, sep) in enumerate(parts))
    m = re.search('[a-zâîûḥṣḍṭẓ]', s)
    if m: s = s[:m.start()] + s[m.start()].upper() + s[m.start() + 1:]
    return s


if __name__ == '__main__':
    # python3 translit.py kahf.js REF_18.json > kahf_tr.txt
    # REF_18.json : translittération « quranphoneticst » de fawazahmed0/quran-api (sourate 18), utilisée
    # uniquement pour savoir où « wa » / « yâ » sont des mots séparés (conjonction, vocatif).
    import json, sys
    src = open(sys.argv[1], encoding='utf-8').read()
    data = json.loads(src[src.index('{'):src.rindex('}') + 1])
    ref = json.load(open(sys.argv[2], encoding='utf-8'))['chapter']
    print('# Sourate Al-Kahf : phonétique générée par scripts/quran/translit.py à partir du texte Tanzil.')
    print('# Une ligne par verset (B = basmala). Ne pas modifier à la main : relancer le script.')
    print('B|' + verse_latin(data['basmala']))
    for i, v in enumerate(data['verses']):
        print(f'{i + 1}|' + verse_latin(v, ref[i]['text'].split()))
