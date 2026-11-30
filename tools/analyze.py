#!/usr/bin/env python3
"""
analyze.py — reads the COBOL source and regenerates the reference docs
(call graph, paragraph index, field index, coverage) into content/. Ship-and-regenerate so the
reference never drifts from the code.

Usage:  python tools/analyze.py [path/to/SHSHAZ22-Karin.TXT]
"""
import sys, re, json, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SRC = ROOT / 'source' / 'SHSHAZ22-Karin.TXT'

VERBS = {'GO','TO','PERFORM','THRU','THROUGH','MOVE','COMPUTE','ADD','SUBTRACT','MULTIPLY',
         'DIVIDE','IF','ELSE','END-IF','INITIALIZE','SEARCH','WHEN','CALL','EXEC','CICS',
         'DISPLAY','NEXT','SENTENCE','VARYING','UNTIL','FROM','BY','GIVING','ROUNDED',
         'END-PERFORM','DEPENDING','ON','SET','EVALUATE','END-EVALUATE','RETURN','END-EXEC',
         'OF','GIVING','ELSE','THEN','AND','OR','NOT','SIZE','ERROR','AT','END'}
FIELD = re.compile(r'\b([A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+)\b')
VERB_SPLIT = re.compile(r'(?=\b(?:MOVE|ADD|SUBTRACT|COMPUTE|INITIALIZE|MULTIPLY|DIVIDE|IF|ELSE|END-IF|PERFORM|GO|DISPLAY|CALL|SET|SEARCH|WHEN|EVALUATE|END-EVALUATE|NEXT|EXIT|STRING|INSPECT)\b)')

def load(path):
    return Path(path).read_text(encoding='utf-8', errors='replace').split('\n')

def build(lines):
    proc = next((i for i,l in enumerate(lines)
                 if re.search(r'\bPROCEDURE\s+DIVISION',l) and l[6:7]!='*'), 0)
    # declared data names (DATA DIVISION) — the authoritative field set
    dname = re.compile(r'^ {0,40}(\d\d)\s+([A-Z][A-Z0-9-]*)')
    data_names = set()
    for i in range(0, proc):
        l = lines[i]
        if len(l) < 8 or l[6:7] in '*-/':
            continue
        m = dname.match(l[6:72])
        if m and m.group(2) not in ('FILLER',):
            data_names.add(m.group(2))
    # 1) paragraph labels (Area A: name + '.')  — standalone OR inline
    para_re = re.compile(r'^ {0,3}([A-Z][A-Z0-9-]*)\.(\s|$)')
    paras = []
    for i in range(proc, len(lines)):
        l = lines[i]
        if len(l) < 8 or l[6:7] in '*-/':
            continue
        m = para_re.match(l[6:72])
        if m and m.group(1) != 'EXIT':
            paras.append((i+1, m.group(1)))
    spans = []
    for idx,(ln,nm) in enumerate(paras):
        end = paras[idx+1][0]-1 if idx+1 < len(paras) else len(lines)
        spans.append({'name':nm,'start':ln,'end':end,'size':end-ln+1})
    names = {s['name'] for s in spans}
    bounds = [(s['start'],s['end'],s['name']) for s in spans]
    def owner(n):
        for a,b,nm in bounds:
            if a<=n<=b: return nm
        return None
    # 2) reconstruct logical statements (join lines, split on periods)
    perf = re.compile(r'\bPERFORM\s+([A-Z][A-Z0-9-]*)(?:\s+(?:THRU|THROUGH)\s+([A-Z][A-Z0-9-]*))?')
    goto = re.compile(r'\bGO\s+TO\s+((?:[A-Z][A-Z0-9-]*\s*)+)')
    callers = collections.defaultdict(set); callees = collections.defaultdict(set)
    pc = collections.Counter(); gc = collections.Counter()
    writes = collections.defaultdict(set); reads = collections.defaultdict(set)
    statements = []          # (start_physical_line, text)
    buf = ''; buf_start = None
    for i in range(proc, len(lines)):
        l = lines[i]
        if len(l) < 8 or l[6:7] in '*/':
            continue
        c = l[6:72].rstrip()
        if not c:
            continue
        if buf_start is None:
            buf_start = i + 1
        buf += ' ' + c
        while '.' in buf:
            k = buf.index('.')
            statements.append((buf_start, buf[:k]))
            buf = buf[k+1:]
            buf_start = i + 1
    for start, stmt in statements:
        cur = owner(start)
        if cur is None:
            continue
        for m in perf.finditer(stmt):
            for t in (m.group(1), m.group(2)):
                if t and t in names:
                    callees[cur].add(t); callers[t].add(cur); pc[t] += 1
        for m in goto.finditer(stmt):
            for t in [x for x in m.group(1).split() if x in names]:
                callees[cur].add(t); callers[t].add(cur); gc[t] += 1
        # a COBOL sentence can hold several statements ("IF … MOVE A TO B ELSE MOVE C TO D");
        # cut it at every verb so that "after TO" never runs into the next statement
        wt, rd = set(), set()
        for seg in VERB_SPLIT.split(stmt):
            seg = seg.strip()
            idents = lambda t: set(re.findall(r'\b([A-Z][A-Z0-9-]*)\b', t))
            m = (re.match(r'(MOVE|ADD)\b(.*?)\bTO\b(.*)$', seg) or re.match(r'(SUBTRACT)\b(.*?)\bFROM\b(.*)$', seg))
            if m:
                rd |= idents(m.group(2)); tgt = re.sub(r'\bGIVING\b.*$', '', m.group(3))
                wt |= idents(tgt)
                if m.group(1) != 'MOVE':
                    rd |= idents(tgt)          # ADD/SUBTRACT also read their target
                continue
            m = re.match(r'COMPUTE\s+([A-Z][A-Z0-9-]*)(.*)$', seg)
            if m:
                wt.add(m.group(1)); rd |= idents(m.group(2)); continue
            m = re.match(r'INITIALIZE\b(.*)$', seg)
            if m:
                wt |= idents(m.group(1)); continue
            rd |= idents(seg)
        for f in (wt | rd) & data_names:
            if f in wt:
                writes[f].add(cur)
            if f in rd:
                reads[f].add(cur)
    return proc+1, spans, callers, callees, pc, gc, writes, reads

def main():
    src = sys.argv[1] if len(sys.argv)>1 else str(DEFAULT_SRC)
    lines = load(src)
    proc, spans, callers, callees, pc, gc, writes, reads = build(lines)
    standalone = sum(1 for s in spans if s['name'][:3] not in ('EX-',) and not s['name'].startswith('EX-'))
    ex = sum(1 for s in spans if s['name'].startswith('EX-'))
    handlers = sum(1 for s in spans if re.match(r'^[RC]\d', s['name']))
    print(f"labels total: {len(spans)}  | exit(EX-*): {ex} | Rnnn/Cnnn handlers: {handlers}")
    print("most-performed:", [x for x in pc.most_common(10) if not x[0].startswith('EX-')][:6])
    orph = [s['name'] for s in spans if not callers.get(s['name'])]
    print("no-caller labels:", len(orph), "e.g.", orph[:6])
    # save
    out = {'source':src,'proc_start':proc,'count':len(spans),'spans':spans,
           'callers':{k:sorted(v) for k,v in callers.items()},
           'callees':{k:sorted(v) for k,v in callees.items()},
           'perform_count':dict(pc),'goto_count':dict(gc),
           'writes':{k:sorted(v) for k,v in writes.items()},
           'reads':{k:sorted(v) for k,v in reads.items()}}
    (ROOT/'tools'/'callgraph.json').write_bytes(json.dumps(out,ensure_ascii=False).encode('utf-8'))
    emit(proc, spans, callers, callees, pc, gc, writes, reads, src)
    emit_coverage(spans, src)



# ----------------------------------------------------------------- emit docs
def emit(proc, spans, callers, callees, pc, gc, writes, reads, src):
    import re as _re
    CONTENT = ROOT / 'content'
    by = {s['name']: s for s in spans}
    is_handler = lambda n: bool(_re.match(r'^[RC]\d', n))
    is_exit = lambda n: n.startswith('EX-')
    is_logic = lambda n: not is_handler(n) and not is_exit(n)
    major = sorted([s for s in spans
                    if is_logic(s['name']) and (s['size'] >= 80 or pc.get(s['name'], 0) >= 5)],
                   key=lambda s: s['start'])
    fm = lambda t, lv, g, o: f"---\ntitle: {t}\nlevel: {lv}\ngroup: {g}\norder: {o}\n---\n\n"
    gen_note = ("> **מסמך זה נוצר אוטומטית** על ידי `tools/analyze.py` מתוך קוד המקור. "
                "אין לערוך אותו ידנית — הריצו מחדש את הכלי לאחר שינוי בקוד כדי לרענן אותו.\n\n")

    # ---- 70 call graph ----
    logic_n = sum(1 for s in spans if is_logic(s['name']))
    hand_n = sum(1 for s in spans if is_handler(s['name']))
    ex_n = sum(1 for s in spans if is_exit(s['name']))
    o = [fm("תרשים קריאות", "רמה 3 · מבנה", "רמה 3", 70),
         "# SHSHAZ22 — תרשים קריאות\n\n", gen_note,
         "## תמונת מבנה\n\n",
         f"התוכנית מכילה **{len(spans)} תוויות Paragraph**, מהן:\n\n"
         f"- **{logic_n}** פסקאות לוגיקה (הזרימה המהותית),\n"
         f"- **{hand_n}** handlers של שדות (`Rnnn`/`Cnnn`, נכנסים דרך `GO TO` מחושב — ראו חלק 1 ונספח א׳),\n"
         f"- **{ex_n}** תוויות יציאה (`EX-…`).\n\n",
         "## רוטינות בשימוש חוזר (הכי־נקראות)\n\n",
         "פסקאות אלו נקראות מכל רחבי התוכנית; שינוי בהן משפיע רחב.\n\n",
         "| Paragraph | מס׳ קריאות | שורות | תפקיד קצר |\n|---|---|---|---|\n"]
    role = {'HACH-LHD':'הוספת שורה ליומן הפלט','HACH-LHD-CHUL':'שורת פלט לחו״ל',
            'MASROUT':'מיסוי במדרגות','MISUI-HON':'מיסוי רווחי הון','GEMYAHID':'ניכוי גמל',
            'HISHUV-CHUL-YESEF':'מס יסף על זיכוי חו״ל','SIDUR-SIMUN-REVHON':'סידור רווחי הון לפי בעלות',
            'BHORADAT-NIK':'הורדת ניכויים מהכנסות','HAN-GIL60':'הנחת גיל 60'}
    for n, c in [x for x in pc.most_common(40) if is_logic(x[0])][:20]:
        s = by.get(n, {})
        o.append(f"| `{n}` | {c} | {s.get('start','?')}–{s.get('end','?')} | {role.get(n,'')} |\n")
    o.append("\n## קשרי הקריאה בין הרוטינות המרכזיות\n\n")
    o.append("לכל רוטינה מרכזית — מי שהיא **קוראת** (callees). מסייע לענות \"אם אשנה כאן, מה עוד רץ\".\n\n")
    for s in major:
        n = s['name']
        cs = [c for c in sorted(callees.get(n, [])) if is_logic(c)]
        if not cs:
            continue
        o.append(f"**`{n}`** ({s['start']}–{s['end']}) → " + ", ".join(f"`{c}`" for c in cs[:16]))
        o.append("  \n")
    o.append("\n## נקודות כניסה בנפילה (fall-through)\n\n")
    roots = [s['name'] for s in spans if is_logic(s['name']) and not callers.get(s['name'])][:20]
    o.append("פסקאות ללא `PERFORM`/`GO TO` מפורש — נכנסים אליהן בנפילה מהפסקה שמעליהן, או שהן שורש הזרימה:\n\n")
    o.append(", ".join(f"`{r}`" for r in roots) + "\n\n---\n\n*נוצר מ־" + Path(src).name + "*\n")
    (CONTENT / '70-call-graph.md').write_bytes(''.join(o).encode('utf-8'))  # LF on every OS

    # ---- 71 paragraph index ----
    o = [fm("אינדקס פסקאות", "רמה 3 · עיון", "רמה 3", 71),
         "# SHSHAZ22 — אינדקס פסקאות\n\n", gen_note,
         "טבלת עיון לכל פסקת לוגיקה: טווח שורות, מי קורא לה (callers), ומה היא קוראת (callees). "
         "ה־handlers מסוג `Rnnn`/`Cnnn` מרוכזים בנספח א׳ ואינם חוזרים כאן.\n\n",
         "| Paragraph | שורות | נקראת ע״י | קוראת ל |\n|---|---|---|---|\n"]
    for s in spans:
        n = s['name']
        if not is_logic(n):
            continue
        cs_in = sorted(callers.get(n, []))
        cs_out = [c for c in sorted(callees.get(n, [])) if is_logic(c)]
        din = ", ".join(f"`{c}`" for c in cs_in[:6]) + (" …" if len(cs_in) > 6 else "") or "—"
        dout = ", ".join(f"`{c}`" for c in cs_out[:6]) + (" …" if len(cs_out) > 6 else "") or "—"
        o.append(f"| `{n}` | {s['start']}–{s['end']} | {din} | {dout} |\n")
    o.append("\n---\n\n*נוצר מ־" + Path(src).name + "*\n")
    (CONTENT / '71-paragraph-index.md').write_bytes(''.join(o).encode('utf-8'))  # LF on every OS

    # ---- 72 field impact index ----
    import re as _re2
    SCRATCH = {'AVODA-GV','S-WORK-10','EZRA','DUMMY','KHD','SHD','NIGHD',
               'IN-NIG-SADE','IN-NIG-COD','IN-NIG-SADE-CHUL','IN-NIG-COD-CHUL','NEKUDA'}
    def meaningful(f):
        if len(f) <= 2: return False                # loop counters I, J, Q, Z, S
        if _re2.match(r'^[A-Z]\d+$', f): return False  # I28, I29 …
        if f in SCRATCH: return False
        if f.startswith('EZ-'): return False         # documented scratch work vars
        return True
    fields = [f for f in (set(writes) | set(reads)) if meaningful(f)]
    # ties broken by name, so every run gives the same order (sets have no stable order)
    scored = sorted(fields, key=lambda f: (-(len(writes.get(f, set())) + len(reads.get(f, set()))), f))
    o = [fm("אינדקס שדות (ניתוח השפעה)", "רמה 3 · עיון", "רמה 3", 72),
         "# SHSHAZ22 — אינדקס שדות (ניתוח השפעה)\n\n", gen_note,
         "לכל שדה משותף בעל תפוצה רחבה: אילו פסקאות **כותבות** אליו ואילו **קוראות** ממנו. "
         "זה הכלי לניתוח השפעה — \"אם אשנה שדה זה, מה יושפע\". (זכרו: כל המשתנים גלובליים — ראו מסמך היסודות.)\n\n"]
    shown = 0
    for f in scored:
        w = sorted(writes.get(f, set())); r = sorted(reads.get(f, set()))
        if len(w) + len(r) < 6:
            continue
        o.append(f"### `{f}`\n\n")
        o.append(f"- **כותבות ({len(w)}):** " + (", ".join(f"`{x}`" for x in w[:18]) + (" …" if len(w) > 18 else "") if w else "—") + "\n")
        o.append(f"- **קוראות ({len(r)}):** " + (", ".join(f"`{x}`" for x in r[:18]) + (" …" if len(r) > 18 else "") if r else "—") + "\n\n")
        shown += 1
        if shown >= 60:
            break
    o.append("---\n\n*נוצר מ־" + Path(src).name + "*\n")
    (CONTENT / '72-field-index.md').write_bytes(''.join(o).encode('utf-8'))  # LF on every OS
    print(f"emitted 70-call-graph, 71-paragraph-index, 72-field-index  (major={len(major)}, fields shown={shown})")


# ------------------------------------------------------------- coverage page
LOC_BOX = re.compile(r'\n> \*\*📍 מיקום בקוד\*\*\n((?:>.*\n)+)')
LOC_NAME = re.compile(r'`([A-Z][A-Z0-9-]*)`')
LOC_RANGE = re.compile(r'(\d{4,5})\s*[–-]\s*(\d{4,5})')
BANDS = [('81', 'טעינה'), ('82', 'רווחי הון'), ('83', 'הכנות'),
         ('84', 'מנועי חישוב'), ('85', 'סיום'), ('86', 'שגרות עזר')]


def read_routine_pages():
    """Each רמה 4 page (content/8xx-*.md) declares what it covers in its
    '📍 מיקום בקוד' box: paragraph names in backticks and line ranges."""
    pages = []
    for f in sorted((ROOT / 'content').glob('8[0-9][0-9]-*.md')):
        text = f.read_text(encoding='utf-8')
        m = re.search(r'^title:\s*(.+)$', text, re.M)
        title = m.group(1).strip() if m else f.stem
        box = LOC_BOX.search(text)
        box = box.group(1) if box else ''
        first = {}
        for m in LOC_NAME.finditer(box):
            first.setdefault(m.group(1), m.start() / max(len(box), 1))
        pages.append({'file': f.name, 'num': f.name[:3], 'title': title,
                      'names': first,   # name → how early in the box it first appears (0…1)
                      'ranges': [(int(a), int(b)) for a, b in LOC_RANGE.findall(box)]})
    return pages


def classify(spans, pages):
    """named → the page that names it; range → the first page whose declared
    range holds its first line; exit → an EX- label nobody claims; none."""
    out = {}
    for s in spans:
        n, st = s['name'], s['start']
        # a page whose title names the paragraph is its home; otherwise the page whose box names it
        # earliest (home pages lead with their own paragraphs, other pages mention it later as a caller)
        word = re.compile(r'(^|[^A-Z0-9-])' + re.escape(n) + r'($|[^A-Z0-9-])')
        named = sorted((p['names'][n], p['file'], p) for p in pages if n in p['names'])
        hit = next((p for p in pages if word.search(p['title'])), None) \
            or (named[0][2] if named else None)
        if hit:
            out[(n, st)] = ('named', hit)
            continue
        hit = next((p for p in pages if any(a <= st <= b for a, b in p['ranges'])), None)
        if hit:
            out[(n, st)] = ('range', hit)
            continue
        out[(n, st)] = ('exit', None) if n.startswith('EX-') else ('none', None)
    return out


def emit_coverage(spans, src):
    pages = read_routine_pages()
    cov = classify(spans, pages)
    total = len(spans)
    cnt = collections.Counter(v[0] for v in cov.values())
    pct = lambda k: f"{100 * cnt[k] / total:.1f}%" if total else '—'
    fm = "---\ntitle: כיסוי התיעוד\nlevel: רמה 3 · עיון\ngroup: רמה 3\norder: 75\n---\n\n"
    o = [fm, "# SHSHAZ22 — כיסוי התיעוד\n\n",
         "> **מסמך זה נוצר אוטומטית** על ידי `tools/analyze.py` מתוך קוד המקור ומתוך דפי רמה 4. "
         "אין לערוך אותו ידנית. הריצו מחדש את הכלי אחרי שינוי בקוד **או** בתיבת \"📍 מיקום בקוד\" של דף ברמה 4, "
         "ואחר כך את `build.py`.\n\n",
         "## איך נקבע הכיסוי\n\n",
         "לכל תווית Paragraph בקוד המקור, הכלי בודק את תיבת \"📍 מיקום בקוד\" שבראש כל דף ברמה 4 (`8xx`):\n\n",
         "1. **דף משלה** — שם הפסקה מופיע בתיבה ככתוב בקוד (למשל `MASROUT`). אם כמה דפים מזכירים אותה — הדף שבכותרתו היא מופיעה, ואם אין כזה, הדף שמזכיר אותה ראשונה בתיבה.\n",
         "2. **בטווח של דף** — השורה הראשונה של הפסקה נמצאת בטווח שורות שהתיבה מצהירה עליו (כך מכוסים דפי המשפחות, "
         "למשל 324 ה־handlers ב־813).\n",
         "3. **תווית יציאה** — `EX-…` שאף דף לא מצהיר עליה; אין בה לוגיקה.\n",
         "4. **לא מכוסה** — כל השאר.\n\n",
         "> **מגבלה:** \"מכוסה\" פירושו שדף לוקח אחריות על הפסקה — בשם או בטווח. זה **לא** אומר שכל שורה בה מוסברת. "
         "דפי משפחה מתארים את הדפוס, לא כל עותק.\n\n",
         "## סיכום\n\n",
         "| מצב | תוויות | חלק |\n|---|---:|---:|\n",
         f"| דף משלה | {cnt['named']} | {pct('named')} |\n",
         f"| בטווח של דף | {cnt['range']} | {pct('range')} |\n",
         f"| תווית יציאה | {cnt['exit']} | {pct('exit')} |\n",
         f"| **לא מכוסה** | **{cnt['none']}** | {pct('none')} |\n",
         f"| **סך הכול** | **{total}** | 100% |\n\n",
         "## לא מכוסה\n\n"]
    key = lambda s: (s['name'], s['start'])
    none = [s for s in spans if cov[key(s)][0] == 'none']
    if none:
        o.append("| Paragraph | שורות |\n|---|---|\n")
        for s in none:
            o.append(f"| `{s['name']}` | {s['start']}–{s['end']} |\n")
        o.append("\n")
    else:
        o.append("אין — כל פסקת לוגיקה שייכת לדף ברמה 4.\n\n")

    by_page = collections.defaultdict(list)
    for s in spans:
        kind, page = cov[key(s)]
        if page:
            by_page[page['file']].append((s, kind))
    o.append("## לפי שלב\n\n| שלב | דפים | תוויות |\n|---|---:|---:|\n")
    for prefix, label in BANDS:
        ps = [p for p in pages if p['num'].startswith(prefix)]
        n = sum(len(by_page[p['file']]) for p in ps)
        o.append(f"| {prefix}x — {label} | {len(ps)} | {n} |\n")
    dup = sorted(n for n, k in collections.Counter(s['name'] for s in spans).items() if k > 1)
    if dup:
        o.append("\n> **שם כפול:** " + ", ".join(
            f"`{n}` (שורות " + ", ".join(str(s['start']) for s in spans if s['name'] == n) + ")" for n in dup) +
            " — אותו שם לשתי פסקאות. זה עובד רק כי אף `PERFORM` או `GO TO` לא פונה אליו; פנייה כזו תהיה דו־משמעית.\n")
    o.append("\n## לפי דף\n\n")
    o.append("לכל דף: מספר התוויות שהוא מכסה, ושמותיהן (מודגש = בשם; רגיל = בטווח).\n\n")
    o.append("| דף | תוויות | שורות | פסקאות |\n|---|---:|---|---|\n")
    for p in pages:
        items = by_page[p['file']]
        if not items:
            o.append(f"| [{p['num']}]({p['file']}) {p['title']} | 0 | — | אין תוויות משלו — הדף מתאר קטע בתוך פסקה של דף אחר |\n")
            continue
        lo = min(s['start'] for s, _ in items)
        hi = max(s['end'] for s, _ in items)
        if len(items) > 40:
            named = [s['name'] for s, k in items if k == 'named']
            shown = ", ".join(f"**`{n}`**" for n in named[:12])
            rest = len(items) - min(len(named), 12)
            names = (shown + ", " if shown else "") + f"ועוד {rest} בטווח"
        else:
            names = ", ".join((f"**`{s['name']}`**" if k == 'named' else f"`{s['name']}`")
                              for s, k in items)
        o.append(f"| [{p['num']}]({p['file']}) {p['title']} | {len(items)} | {lo}–{hi} | {names} |\n")
    exits = [s for s in spans if cov[key(s)][0] == 'exit']
    o.append(f"\n## תוויות יציאה ({len(exits)})\n\n")
    o.append(", ".join(f"`{s['name']}`" for s in exits) + "\n\n" if exits else "אין.\n\n")
    o.append("---\n\n*נוצר מ־" + Path(src).name + "*\n")
    (ROOT / 'content' / '75-coverage.md').write_bytes(''.join(o).encode('utf-8'))  # LF on every OS
    print(f"emitted 75-coverage  (named={cnt['named']}, range={cnt['range']}, "
          f"exit={cnt['exit']}, none={cnt['none']}, total={total})")


if __name__ == '__main__':
    main()
