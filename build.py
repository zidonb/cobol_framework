#!/usr/bin/env python3
"""
Static-site builder for the SHSHAZ22 Hebrew documentation.

Auto-discovery: every *.md file in content/ becomes a page automatically.
You NEVER edit a manifest. Placement is taken from:

  1. A small front-matter block at the very top of the file (recommended):

         ---
         title: מנוע החישוב ליחיד
         level: רמה 2 · חלק 4
         group: רמה 2
         order: 24            # optional; overrides the filename number
         slug: individual-engine   # optional; overrides the filename
         ---

  2. Otherwise, sensible defaults from the FILENAME:
         24-individual-engine.md   ->  order 24, slug "individual-engine"
     and the title falls back to the first "# H1" in the file.

To add a document:  drop a .md file in content/  ->  run  python build.py
Ordering is just the numeric filename prefix (or front-matter `order`).
Grouping in the sidebar is the `group` value, in first-seen order.
"""

from pathlib import Path
import json, re, shutil, html as _html
import mistune
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / 'content'
SITE = ROOT / 'site'
CFG = json.loads((ROOT / 'config.json').read_text(encoding='utf-8'))

md = mistune.create_markdown(plugins=['table', 'strikethrough'])


# ---------------------------------------------------------------- discovery
def parse_front_matter(text):
    """Return (meta_dict, body_without_front_matter)."""
    if text.startswith('---'):
        end = text.find('\n---', 3)
        if end != -1:
            block = text[3:end].strip()
            body = text[end + 4:].lstrip('\n')
            meta = {}
            for line in block.splitlines():
                if ':' in line:
                    k, v = line.split(':', 1)
                    meta[k.strip().lower()] = v.strip()
            return meta, body
    return {}, text


def first_h1(body):
    m = re.search(r'^\#\s+(.+)$', body, re.M)
    if not m:
        return None
    t = m.group(1).strip()
    t = re.sub(r'^SHSHAZ22\s*[—\-–]\s*', '', t)  # trim the program-name prefix
    return t


def discover():
    docs = []
    for path in sorted(CONTENT.glob('*.md')):
        raw = path.read_text(encoding='utf-8')
        meta, body = parse_front_matter(raw)
        # order
        num = re.match(r'^(\d+)', path.stem)
        order = int(meta['order']) if meta.get('order', '').isdigit() else (int(num.group(1)) if num else 999)
        # slug
        slug = meta.get('slug') or re.sub(r'^\d+[-_]?', '', path.stem) or path.stem
        # title
        title = meta.get('title') or first_h1(body) or slug
        docs.append({
            'path': path, 'body': body,
            'order': order, 'slug': slug, 'title': title,
            'level': meta.get('level', ''),
            'group': meta.get('group', 'כללי'),
            'file': path.name,
        })
    docs.sort(key=lambda d: (d['order'], d['slug']))
    return docs


# ---------------------------------------------------------------- rendering
def slugify(s):
    s = re.sub(r'[^\w\u0590-\u05ff -]', '', s).strip().replace(' ', '-')
    return s or 'section'


def build_xref(docs):
    """('חלק N' -> Nth level-2 doc) and ('נספח א׳' -> first appendix doc)."""
    l2 = [d['slug'] for d in docs if d['group'] == 'רמה 2']
    xr = [(re.compile(rf'(?<![\w־])חלק {i}(?![\w־])'), slug) for i, slug in enumerate(l2, 1)]
    appendix = next((d['slug'] for d in docs if d['group'] == 'נספחים'), None)
    if appendix:
        xr.append((re.compile(r'נספח א׳'), appendix))
    return xr


def linkify(soup, current, xref):
    SKIP = {'a', 'code', 'pre', 'h1', 'h2', 'h3'}
    for node in list(soup.find_all(string=True)):
        if node.parent.name in SKIP or any(p.name in SKIP for p in node.parents):
            continue
        if any(p.name == 'div' and 'mermaid' in (p.get('class') or []) for p in node.parents):
            continue
        text = str(node)
        hit = None
        for rx, slug in xref:
            if slug == current:
                continue
            m = rx.search(text)
            if m:
                hit = (m, slug); break
        if not hit:
            continue
        m, slug = hit
        frag = BeautifulSoup(
            f'{_html.escape(text[:m.start()])}'
            f'<a class="xref" href="{slug}.html">{_html.escape(m.group(0))}</a>'
            f'{_html.escape(text[m.end():])}', 'html.parser')
        node.replace_with(frag)


def attach_captions(soup):
    for p in soup.find_all('p'):
        code = p.find('code')
        if code and p.get_text(strip=True).startswith('📄') and code == p.find():
            pre = p.find_next_sibling()
            if pre and pre.name == 'pre':
                fig = soup.new_tag('figure'); fig['class'] = 'code-figure'
                cap = soup.new_tag('div'); cap['class'] = 'code-caption'
                cap.string = code.get_text().replace('📄', '').strip()
                pre.insert_before(fig); fig.append(cap); fig.append(pre.extract())
                p.decompose()


def add_anchors(soup):
    for h in soup.find_all(['h2', 'h3']):
        a = soup.new_tag('a', href='#' + h['id']); a['class'] = 'h-anchor'; a.string = '#'
        h.insert(0, a)


def convert_mermaid(soup):
    has = False
    for code in list(soup.find_all('code')):
        cls = code.get('class') or []
        if any('mermaid' in c for c in cls):
            div = soup.new_tag('div'); div['class'] = 'mermaid'; div['dir'] = 'ltr'
            div.string = code.get_text()
            target = code.parent if code.parent and code.parent.name == 'pre' else code
            target.replace_with(div); has = True
    return has


def prepare(body, slug, xref):
    soup = BeautifulSoup(md(body), 'html.parser')
    toc, seen = [], {}
    for h in soup.find_all(['h2', 'h3']):
        base = slugify(h.get_text(' ', strip=True)); n = seen.get(base, 0); seen[base] = n + 1
        h['id'] = base if not n else f'{base}-{n + 1}'
        toc.append((h.name, h.get_text(' ', strip=True), h['id']))
    attach_captions(soup)
    has_mm = convert_mermaid(soup)
    linkify(soup, slug, xref)
    sections = []
    for h in soup.find_all('h2'):
        txt = []
        for sib in h.find_next_siblings():
            if sib.name == 'h2':
                break
            txt.append(sib.get_text(' ', strip=True))
        sections.append({'id': h['id'], 'heading': h.get_text(' ', strip=True),
                         'text': re.sub(r'\s+', ' ', ' '.join(txt))[:1200]})
    add_anchors(soup)
    return str(soup), toc, sections, has_mm


# ---------------------------------------------------------------- templates
def docs_nav(docs, active=''):
    out, groups = [], {}
    for d in docs:
        groups.setdefault(d['group'], []).append(d)
    for g, items in groups.items():
        if g:
            out.append(f'<div class="nav-group">{g}</div>')
        for d in items:
            cls = 'active' if d['slug'] == active else ''
            out.append(f'<a class="doc-link {cls}" href="{d["slug"]}.html">'
                       f'<div class="doc-title">SHSHAZ22 — {d["title"]}</div>'
                       f'<div class="doc-level">{d["level"]}</div></a>')
    return ''.join(out)


def sidebars(docs, active, toc):
    toc_html = ''.join(f'<li class="{tag}"><a href="#{hid}">{title}</a></li>' for tag, title, hid in toc)
    return (f'<aside class="docs-panel"><div class="panel-kicker">מסמכים</div>'
            f'<nav class="docs-list">{docs_nav(docs, active)}</nav>'
            f'<a class="all-docs" href="index.html">← לכל המסמכים</a></aside>'
            f'<aside class="toc-panel"><div class="toc-title">בעמוד זה</div>'
            f'{f"<ol class=\"toc-list\">{toc_html}</ol>" if toc_html else ""}</aside>')


def header():
    return (f'<header class="topbar"><div class="brand"><div class="brand-logo">S22</div>'
            f'<div><div class="brand-title">{CFG["siteTitle"]}</div>'
            f'<div class="brand-sub">מפת מערכת וחישובי מס ב־COBOL</div></div></div>'
            f'<div class="top-actions"><button class="action-btn" data-search>⌕ חיפוש</button>'
            f'<button class="action-btn icon-btn" data-theme title="מצב תצוגה">◐</button>'
            f'<button class="action-btn mobile-menu">☰</button></div></header>')


def dialog():
    return ('<div class="search-dialog"><div class="search-box">'
            '<input id="global-search" placeholder="חיפוש בכל התיעוד…" autocomplete="off">'
            '<div class="search-hint">חיפוש בכותרות ובתוכן כל המסמכים</div>'
            '<div class="search-results"></div></div></div>')


HEAD = ('<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">')


# ---------------------------------------------------------------- build
def main():
    docs = discover()
    if not docs:
        print('no .md files in content/ — nothing to build'); return
    SITE.mkdir(exist_ok=True)
    (SITE / 'assets').mkdir(exist_ok=True)
    for f in ('style.css', 'app.js'):
        shutil.copy2(ROOT / 'assets' / f, SITE / 'assets' / f)
    if (ROOT/'assets'/'mermaid.min.js').exists():
        shutil.copy2(ROOT/'assets'/'mermaid.min.js', SITE/'assets'/'mermaid.min.js')
    xref = build_xref(docs)

    home = (f'{HEAD}<title>{CFG["siteTitle"]}</title><link rel="stylesheet" href="assets/style.css"></head>'
            f'<body>{header()}{sidebars(docs, "", [])}<main class="home-main"><section class="home-card">'
            f'<div class="home-eyebrow">COBOL · מס הכנסה · 2022</div>'
            f'<h1>תיעוד עברי נגיש<br>לתוכנית SHSHAZ22</h1>'
            f'<p>אתר סטטי, מהיר וניתן להרחבה. כל קובץ Markdown חדש בתיקיית <code>content/</code> '
            f'הופך אוטומטית לעמוד, נוסף לתפריט ונכנס לחיפוש חופשי בטקסט.</p>'
            f'<div class="home-actions"><a class="primary" href="{docs[0]["slug"]}.html">התחלת הקריאה</a>'
            f'<button class="tool-btn" data-search>חיפוש בתיעוד</button></div></section></main>'
            f'{dialog()}<script src="assets/app.js"></script></body></html>')
    (SITE / 'index.html').write_text(home, encoding='utf-8')

    search_index = []
    for i, d in enumerate(docs):
        body, toc, sections, has_mm = prepare(d['body'], d['slug'], xref)
        search_index.append({'slug': d['slug'], 'title': d['title'], 'level': d['level'], 'sections': sections})
        prev = (f'<a href="{docs[i-1]["slug"]}.html">→ {docs[i-1]["title"]}</a>' if i else '<span></span>')
        nxt = (f'<a href="{docs[i+1]["slug"]}.html">{docs[i+1]["title"]} ←</a>' if i + 1 < len(docs) else '<span></span>')
        page = (f'{HEAD}<title>{d["title"]} · {CFG["siteTitle"]}</title>'
                f'<link rel="stylesheet" href="assets/style.css"></head><body>{header()}{sidebars(docs, d["slug"], toc)}'
                f'<main class="main"><section class="paper"><header class="doc-head">'
                f'<div class="doc-meta"><span class="status">עדכני</span><span>{d["level"]}</span></div>'
                f'<h1>SHSHAZ22 — {d["title"]}</h1><h2>{d["level"]}</h2>'
                f'<p class="doc-summary">תיעוד עברי של רכיב התוכנית, תוך שמירה על שמות השדות, הפסקאות ומספרי השורות בקוד המקור.</p>'
                f'<div class="doc-tools"><button class="tool-btn" data-print>הדפסה / PDF</button>'
                f'<button class="tool-btn" data-copy>העתקת קישור</button>'
                f'<span class="source-pill">מקור: {d["file"]}</span></div></header>'
                f'<article class="article">{body}<nav class="pager">{prev}{nxt}</nav>'
                f'<div class="footer">תיעוד SHSHAZ22 · נבנה אוטומטית מקובצי Markdown</div></article></section></main>'
                f'{dialog()}' + ("<script src=\"assets/mermaid.min.js\"></script><script>mermaid.initialize({startOnLoad:true,theme:'neutral',securityLevel:'loose',flowchart:{useMaxWidth:true,htmlLabels:true}});</script>" if has_mm else "") + f'<script src="assets/app.js"></script></body></html>')
        (SITE / f'{d["slug"]}.html').write_text(page, encoding='utf-8')

    (SITE / 'search-index.json').write_text(json.dumps(search_index, ensure_ascii=False), encoding='utf-8')
    print(f'built {len(docs)} document(s):')
    for d in docs:
        print(f'  [{d["order"]:>3}] {d["group"]:<8} {d["slug"]:<28} ← {d["file"]}')


if __name__ == '__main__':
    main()
