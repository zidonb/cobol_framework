#!/usr/bin/env python3
"""
analyze.py — reads the COBOL source and regenerates the reference docs
(call graph, paragraph index, field index, coverage, output codes) into content/. Ship-and-regenerate so the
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
    emit_output_codes(lines, spans, callees, src)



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


# --------------------------------------------------------- output-code page
# Every place the program writes a reason code to the output journal KHD(NIGHD).
KHD_LIT = re.compile(r'MOVE +(\d{1,3}) +TO +KHD *\( *NIGHD *\)')
KHD_OFF = re.compile(r'KHD *\( *NIGHD *\) *= *(SW-TAB(?:-NEW)?) *\+ *(\d+)\b(?! *[-+])')
KHD_LAYER = re.compile(r'KHD *\( *NIGHD *\) *= *(SW-TAB(?:-NEW)?) *\+ *I-TAB *(?:- *(\d+))?')
LAYER_IF = re.compile(r'IF +I-TAB +> +(\d+)(?: +AND +< +(\d+))?')
SET_BASE = re.compile(r'MOVE +(\d{3}) +TO +(SW-TAB(?:-NEW)?)\b')
SHD_MOVE = re.compile(r'MOVE +(.+?) +TO +SHD *\( *NIGHD *\)')
SHD_COMP = re.compile(r'SHD *\( *NIGHD *\) *(?:ROUNDED *)?= *(.*?)\.?\s*$')
VERB_START = re.compile(r'^\s*(MOVE|COMPUTE|ADD|SUBTRACT|IF|ELSE|END-IF|PERFORM|GO|[A-Z0-9-]+\.)')
NEW_ROW = lambda t: ('NIGHD' in t and 'ADD' in t) or 'KHD' in t
ENGINES_END = 12070          # HACOL: below this line every engine sets its own SW-TAB first
LAYERS = 21                  # rows of TAVLATEZER / MASTABB1


def _code_text(lines, i):
    """Program text of 1-based line i (columns 8–72); '' for a comment line."""
    l = lines[i - 1] if 0 < i <= len(lines) else ''
    return '' if len(l) > 6 and l[6] in '*/' else l[7:72]


def _amount(lines, i):
    """The value moved to SHD(NIGHD) for the journal row whose code is set on line i.
    The amount may be set just before or just after the code, inside the same row,
    and a COMPUTE may run on to the next line."""
    t = _code_text(lines, i)
    k = t.find('KHD')
    tidy = lambda x: re.sub(r'\s+', ' ', x).strip().rstrip('.').strip()
    def found(part, j):
        m = SHD_MOVE.search(part)
        if m:
            return tidy(m.group(1))
        m = SHD_COMP.search(part)
        if not m:
            return None
        expr = m.group(1)
        while j and not expr.strip() or (j and expr.count('(') > expr.count(')')):
            j += 1
            nxt = _code_text(lines, j)
            if VERB_START.match(nxt):
                break
            expr += ' ' + nxt
        return tidy(expr)
    ahead = [(t[k:], i)] + [(_code_text(lines, j), j) for j in range(i + 1, i + 5)]
    for n, (part, j) in enumerate(ahead):
        if n and NEW_ROW(part):
            break
        a = found(part, j)
        if a:
            return a
    behind = [(t[:k], None)] + [(_code_text(lines, j), j) for j in range(i - 1, i - 5, -1)]
    for n, (part, j) in enumerate(behind):
        a = found(part, j)
        if a:
            return a
        if n and NEW_ROW(part):
            break
    return ''


def _read_dictionary():
    """Appendix B: the official dictionary (kod → meaning) and the hand table of SW-TAB + n."""
    f = ROOT / 'content' / '91-appendix-output-codes.md'
    text = f.read_text(encoding='utf-8') if f.exists() else ''
    dic, hand = {}, {}
    if '## המילון המלא' in text:
        part = text[text.index('## המילון המלא'):]
        for m in re.finditer(r'^\| (\d{3}) \| (.*?) \|\s*$', part, re.M):
            v = m.group(2).strip()
            if v and v != '—':
                dic[int(m.group(1))] = v
    if '## קודי הנמקה מחושבים' in text:
        part = text[text.index('## קודי הנמקה מחושבים'):]
        part = part[:part.find('\n## ', 3)]
        for m in re.finditer(r'^\| (\d{1,2}) \| (\d{3}) \| (.*?) \|', part, re.M):
            hand[int(m.group(1))] = (int(m.group(2)), m.group(3).strip())
    return dic, hand


def emit_output_codes(lines, spans, callees, src):
    starts = sorted((s['start'], s['name']) for s in spans)
    def para(i):
        lo, hi, best = 0, len(starts) - 1, None
        while lo <= hi:
            mid = (lo + hi) // 2
            if starts[mid][0] <= i:
                best, lo = starts[mid], mid + 1
            else:
                hi = mid - 1
        return best
    pages = read_routine_pages()
    cov = classify(spans, pages)
    def page_of(i):
        b = para(i)
        if not b:
            return None
        hit = cov.get((b[1], b[0]))
        return hit[1] if hit and hit[1] else None

    base = {'SW-TAB': None, 'SW-TAB-NEW': None}
    sites = collections.defaultdict(list)   # code → [(kind, line, paragraph, amount, detail)]
    offsets = collections.defaultdict(set)  # n → {600, 700}
    layer_if = None
    for i in range(1, len(lines) + 1):
        t = _code_text(lines, i)
        if not t.strip():
            continue
        for m in SET_BASE.finditer(t):
            base[m.group(2)] = int(m.group(1))
        m = LAYER_IF.search(t)
        if m:
            layer_if = (int(m.group(1)) + 1, int(m.group(2)) - 1 if m.group(2) else LAYERS)
        p = para(i)
        pname = p[1] if p else '?'
        for m in KHD_LIT.finditer(t):
            sites[int(m.group(1))].append(('lit', i, pname, _amount(lines, i), ''))
        m = KHD_OFF.search(t)
        if m:
            n = int(m.group(2))
            bases = [base[m.group(1)]] if i < ENGINES_END and base[m.group(1)] else \
                ([600, 700] if m.group(1) == 'SW-TAB' else [630, 730])
            for b in bases:
                offsets[n].add(b)
                sites[b + n].append(('off', i, pname, _amount(lines, i), f"`{m.group(1)}` + {n}"))
            continue
        m = KHD_LAYER.search(t)
        if m and layer_if:
            sub = int(m.group(2) or 0)
            bases = [600, 700] if m.group(1) == 'SW-TAB' else [630, 730]
            for b in bases:
                for layer in range(layer_if[0], layer_if[1] + 1):
                    sites[b + layer - sub].append(('layer', i, pname, f"MASTABB1 ({layer})",
                                                   f"שכבה {layer}"))
    echo_r = sorted(int(n[1:]) for n, cs in callees.items()
                    if re.match(r'^R\d+$', n) and 'HACH-LHD' in cs)
    echo_c = sorted(int(n[1:]) for n, cs in callees.items()
                    if re.match(r'^C\d+$', n) and 'HACH-LHD-CHUL' in cs)

    dic, hand = _read_dictionary()
    # ---- check the hand table of Appendix B against the code
    problems = []
    for n, (kod, desc) in sorted(hand.items()):
        if kod != 600 + n:
            problems.append(f"n = {n}: בטבלה הקוד {kod}, אבל 600 + {n} = {600 + n}")
        if n not in offsets:
            problems.append(f"n = {n} ({600 + n}): בטבלה, אבל אין בקוד `SW-TAB + {n}`")
            continue
        amounts = ' '.join(a for k, _, _, a, _ in sites[600 + n] if k == 'off')
        for name in re.findall(r'`([A-Z][A-Z0-9-]+)`', desc):
            if name not in amounts and name not in ('HISHUV-HANACHA', 'HEVMAS'):
                problems.append(f"n = {n} ({600 + n}): התיאור מזכיר `{name}`, אבל הסכום שנרשם בקוד הוא `{amounts}`")
        for pctv in re.findall(r'(\d{1,2})%', desc.split('(')[0]):
            if f"0.{int(pctv):02d}" not in amounts.replace('0.1 ', '0.10 ') and n not in (15, 16, 51, 57, 59):
                problems.append(f"n = {n} ({600 + n}): התיאור אומר {pctv}%, אבל בקוד `{amounts}`")
    for n in sorted(offsets):
        if n not in hand:
            problems.append(f"n = {n} ({600 + n}): נכתב בקוד, אבל חסר בטבלה")
    for msg in problems:
        print("  ! 91:", msg)

    # ---- page
    kinds = {'lit': 'קבוע', 'off': 'בסיס + n', 'layer': 'שכבת מס'}
    written = sorted(sites)
    echo_all = sorted(set(echo_r) | set(echo_c))
    every = set(written) | set(echo_all)
    no_meaning = [c for c in written if c not in dic and not (c % 100 in hand and c // 100 in (6, 7))]
    never = sorted(set(dic) - every)
    fm = ("---\ntitle: קודי פלט — מתוך הקוד\nlevel: נספח ב׳ · נוצר מהקוד\ngroup: נספחים\norder: 92\n---\n\n")
    o = [fm, "# SHSHAZ22 — קודי פלט: מה התוכנית כותבת בפועל\n\n",
         "> **מסמך זה נוצר אוטומטית** על ידי `tools/analyze.py` מתוך קוד המקור ומתוך [נספח ב׳](91-appendix-output-codes.md). "
         "אין לערוך אותו ידנית. הריצו מחדש את הכלי אחרי שינוי בקוד או בנספח ב׳, ואחר כך את `build.py`.\n\n",
         "## איך נבנה הדף\n\n",
         "[נספח ב׳](91-appendix-output-codes.md) מתחיל מהמילון הרשמי ושואל \"מה המשמעות של קוד N\". הדף הזה מתחיל מהקוד ושואל "
         "\"אילו קודים התוכנית יכולה לרשום ליומן, איפה, ואיזה סכום לצידם\". הכלי מוצא ארבע דרכים לכתוב ל־`KHD (NIGHD)`:\n\n",
         "1. **קבוע** — `MOVE 836 TO KHD (NIGHD)`.\n",
         "2. **בסיס + n** — `COMPUTE KHD (NIGHD) = SW-TAB + 18`. הבסיס הוא ה־`MOVE … TO SW-TAB` האחרון לפני השורה "
         "(600 או 700). בשגרות שאחרי המנועים (משורה 12070) הבסיס תלוי במי שקרא, ולכן נרשמים שניהם.\n",
         "3. **שכבת מס** — `TABMAS-LHD` רושמת את המס של כל שכבה, לפי `SW-TAB` או `SW-TAB-NEW` (630/730) ומספר השכבה.\n",
         "4. **הד של קלט** — `HACH-LHD` רושמת את קוד הקלט עצמו (`IN-NIG-COD`), ו־`HACH-LHD-CHUL` את קוד הקלט של חו״ל. "
         "קוד נחשב מהודהד אם ה־handler שלו (`Rnnn` / `Cnnn`, אחד לכל קוד — [813](813-rnnn-handlers.md), [814](814-teina-chul.md)) "
         "מבצע את השגרה.\n\n",
         "**הסכום** הוא מה שמועבר ל־`SHD (NIGHD)` באותה שורת יומן — לפני הקוד או אחריו. כשאין משמעות במילון, הוא הרמז הטוב ביותר.\n\n",
         "**המשמעות** מועתקת מהמילון הרשמי, או מהטבלה של נספח ב׳ (מסומן *(נספח ב׳)*). כשהיא לא מתאימה לסכום — "
         "למשל 032, שהמילון קורא לו \"רווח של מוסד כספי\" והתוכנית רושמת בו `BRIPUY` — **הסכום קובע**: "
         "מספר קוד פלט לא תמיד נושא את המשמעות של אותו מספר בטופס ([נספח ב׳](91-appendix-output-codes.md)).\n\n",
         "> **מגבלה:** הכלי קורא את הקוד, לא מריץ אותו. קוד ברשימה הוא קוד ש**יכול** להירשם; אם הוא נרשם בפועל תלוי בתנאים שסביב השורה. "
         "סכום שהוא ביטוי (`AVODA-GV * (-1)`) מוצג כמו שהוא.\n\n",
         "## סיכום\n\n",
         "| | קודים |\n|---|---:|\n",
         f"| נכתבים כקבוע | {len({c for c in written if any(k == 'lit' for k, *_ in sites[c])})} |\n",
         f"| נכתבים כבסיס + n | {len({c for c in written if any(k == 'off' for k, *_ in sites[c])})} |\n",
         f"| נכתבים כשכבת מס | {len({c for c in written if any(k == 'layer' for k, *_ in sites[c])})} |\n",
         f"| **סך הקודים שנכתבים ישירות** | **{len(written)}** |\n",
         f"| מהם **בלי משמעות** במילון הרשמי או בטבלה של נספח ב׳ | **{len(no_meaning)}** |\n",
         f"| קודי קלט שמהודהדים (`R` / `C`) | {len(echo_r)} / {len(echo_c)} |\n",
         f"| קודים במילון הרשמי | {len(dic)} |\n",
         f"| מהם שהתוכנית לא כותבת בשום דרך | {len(never)} |\n\n",
         "## בדיקת הטבלה בנספח ב׳\n\n",
         "הטבלה \"קודי הנמקה מחושבים\" בנספח ב׳ נכתבה ביד. הכלי משווה כל שורה בה לקוד: שהקוד הוא 600 + n, ש־`SW-TAB + n` קיים, "
         "שהשדות שהתיאור מזכיר הם הסכום שנרשם, ושהשיעור שבתיאור מופיע בנוסחה.\n\n"]
    if problems:
        o += [f"- ⚠️ {msg}\n" for msg in problems] + ["\n"]
    else:
        o.append(f"✅ כל {len(hand)} השורות תואמות לקוד.\n\n")
    seven = sorted(n for n in offsets if 600 in offsets[n] and 700 not in offsets[n])
    if seven:
        o.append("**לא כל n נכתב בשני הבסיסים.** במעבר של בן/בת הזוג בחישוב הנפרד (בסיס 700) לא נכתבים: "
                 + ", ".join(f"{700 + n}" for n in seven) + " — הם נכתבים רק בבסיס 600. ההסבר בנספח ב׳.\n\n")
    o += ["## כל הקודים שנכתבים ישירות\n\n",
          "לכל קוד: איך הוא נכתב, איפה (פסקה ושורה, ואחריהם הדף שמסביר את המקום), הסכום שלצידו, והמשמעות. "
          "\"אין במילון\" = הקוד לא מופיע במילון הרשמי, ולכן הסכום הוא הרמז היחיד.\n\n",
          "| קוד | איך | נכתב ב־ (ודף ההסבר) | הסכום | משמעות |\n|---|---|---|---|---|\n"]
    for c in written:
        ss = sites[c]
        how = ' / '.join(dict.fromkeys(kinds[k] if k != 'off' else d for k, _, _, _, d in ss))
        if all(k == 'layer' for k, *_ in ss):
            how = ' / '.join(dict.fromkeys(d for *_, d in ss))
        where = dict.fromkeys(f"`{p}` {i}" for _, i, p, _, _ in ss)
        where = ', '.join(list(where)[:4]) + (f" ועוד {len(where) - 4}" if len(where) > 4 else '')
        amt = ' / '.join(dict.fromkeys(f"`{a}`" for *_, a, _ in [(k, i, p, a, d) for k, i, p, a, d in ss] if a)) or '—'
        if c in dic:
            meaning = dic[c]
        elif c % 100 in hand and c // 100 in (6, 7) and any(k == 'off' for k, *_ in ss):
            meaning = hand[c % 100][1] + ' *(נספח ב׳)*' + (' — בן/בת הזוג' if c >= 700 else '')
        else:
            meaning = '**אין במילון**'
        pg = dict.fromkeys(f"[{q['num']}]({q['file']})" for q in (page_of(i) for _, i, *_ in ss) if q)
        o.append(f"| {c:03d} | {how} | {where}" + (f" · {', '.join(pg)}" if pg else '') + f" | {amt} | {meaning} |\n")
    o += ["\n## קודי קלט שמהודהדים ליומן\n\n",
          "הקודים האלה נרשמים ליומן בדיוק כפי שהגיעו בקלט (קוד הפלט = קוד הקלט). מסומן ב־* — קוד שאינו במילון הרשמי.\n\n",
          f"**מטופס 1301 ({len(echo_r)}):** " + ', '.join(f"{c:03d}" + ('' if c in dic else '*') for c in echo_r) + "\n\n",
          f"**מנתוני חו״ל ({len(echo_c)}):** " + ', '.join(f"{c:03d}" + ('' if c in dic else '*') for c in echo_c) + "\n\n",
          "## במילון — ולא נכתבים בשום דרך\n\n",
          "קודים שבמילון הרשמי, שהתוכנית לא כותבת לא כקבוע, לא כבסיס + n, לא כשכבה ולא כהד. ייתכן שהם שייכים לשנים אחרות "
          "או למערכת אחרת שמשתמשת באותו מילון.\n\n"]
    o.append((', '.join(f"{c:03d}" for c in never) if never else "אין.") + "\n\n")
    o.append("---\n\n*נוצר מ־" + Path(src).name + " ומ־91-appendix-output-codes.md*\n")
    (ROOT / 'content' / '92-output-codes-from-code.md').write_bytes(''.join(o).encode('utf-8'))  # LF on every OS
    print(f"emitted 92-output-codes-from-code  (written={len(written)}, no meaning={len(no_meaning)}, "
          f"echo R/C={len(echo_r)}/{len(echo_c)}, dictionary={len(dic)}, never written={len(never)}, "
          f"appendix-B problems={len(problems)})")


if __name__ == '__main__':
    main()
