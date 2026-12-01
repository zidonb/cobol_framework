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
Grouping in the sidebar is the `group` value. Groups appear in the order
given by `groupOrder` in config.json; groups not listed there come after,
in first-seen order.

Links for readers of the raw .md files (VS Code) — every build also:
  * turns cross-references in content/*.md into real Markdown links
    ("חלק 2", "חלק 4 §5", "נספח א׳", and the phrases in config.json
    `linkAliases`), skipping code, headings, Mermaid and existing links;
  * rewrites the generated previous/next block at the end of every .md
    (between <!-- nav:start --> and <!-- nav:end -->; don't edit it by hand);
  * rewrites the generated contents list in README.md
    (between <!-- contents:start --> and <!-- contents:end -->).
Heading anchors use the same rules as VS Code / GitHub, so one link
(`22-capital-gains.md#3-...`) works both in VS Code and in the HTML site,
where the build turns `xx.md` links into `slug.html`.
"""

from pathlib import Path
import json, re, shutil, unicodedata, html as _html
import mistune
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / 'content'
SITE = ROOT / 'site'
README = ROOT / 'README.md'
CFG = json.loads((ROOT / 'config.json').read_text(encoding='utf-8'))

md = mistune.create_markdown(plugins=['table', 'strikethrough'])


def read_text(path):
    """Read UTF-8 exactly as stored (no newline translation)."""
    return path.read_bytes().decode('utf-8')


def write_text(path, text):
    """Write UTF-8 with LF line endings on every OS; skip if unchanged."""
    data = text.encode('utf-8')
    if path.exists() and path.read_bytes() == data:
        return False
    path.write_bytes(data)
    return True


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
        raw = read_text(path)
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
    first_seen = []
    for d in sorted(docs, key=lambda d: (d['order'], d['slug'])):
        if d['group'] not in first_seen:
            first_seen.append(d['group'])
    listed = list(CFG.get('groupOrder', []))
    ranked = listed + [g for g in first_seen if g not in listed]
    docs.sort(key=lambda d: (ranked.index(d['group']), d['order'], d['slug']))
    return docs


# ---------------------------------------------------------------- anchors
def gh_slug(text):
    """Heading -> anchor, the way VS Code and GitHub do it (github-slugger):
    lower-case, drop everything but letters/marks/digits/'_'/'-'/spaces,
    then each whitespace -> '-'."""
    out = []
    for ch in text.strip().lower():
        cat = unicodedata.category(ch)
        if ch == '-' or ch.isspace() or cat[0] in 'LMN' or cat == 'Pc':
            out.append('-' if ch.isspace() else ch)
    return ''.join(out)


def heading_ids(soup):
    """Give every h1-h6 its VS Code/GitHub anchor (duplicates: -1, -2, ...)."""
    seen = {}
    for h in soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6']):
        base = gh_slug(h.get_text())
        if base in seen:
            seen[base] += 1
            sid = gh_slug(f'{base}-{seen[base]}')
        else:
            seen[base] = 0
            sid = base
        h['id'] = sid


def doc_headings(body):
    """[(tag, text, id)] for a document body, as both renderers will see it."""
    soup = BeautifulSoup(md(strip_nav(body)), 'html.parser')
    heading_ids(soup)
    return [(h.name, h.get_text(), h['id']) for h in soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'])]


# ---------------------------------------------------------------- .md links
NAV_START, NAV_END = '<!-- nav:start -->', '<!-- nav:end -->'
NAV_RX = re.compile(r'\n*' + re.escape(NAV_START) + r'.*?' + re.escape(NAV_END) + r'\n?', re.S)
TOC_START, TOC_END = '<!-- contents:start -->', '<!-- contents:end -->'
TOC_HEADING = 'תוכן העניינים'
HEB = 'א-ת'
PREFIX = '[בלמהוש]{0,2}'           # Hebrew one-letter prefixes: בחלק, לנספח, ובחלק ...
# pieces of a line that must not be touched: inline code, links/images, HTML/comments, URLs
PROTECT = re.compile(r'(`+).*?\1|!?\[[^\]]*\]\([^)]*\)|<[^>\n]+>|https?://\S+')


def strip_nav(body):
    return NAV_RX.sub('\n', body).rstrip('\n') + '\n'


def section_anchor(headings, sec):
    """'5' or '3.1' -> anchor of the heading numbered that way ('5. ...', '3.1 ...')."""
    rx = re.compile(rf'^{re.escape(sec)}(?:\.|\s)')
    return next((hid for tag, text, hid in headings
                 if tag in ('h2', 'h3') and rx.match(text.strip())), None)


def link_rules(docs):
    """Ordered (regex, resolver) pairs. A resolver gets (match, current_doc) and
    returns (link_text, target) or None. Target is 'file.md', 'file.md#a' or '#a'.
    Group 2 of every regex is the text that becomes the link."""
    by_file = {d['file']: d for d in docs}
    l2 = [d for d in docs if d['group'] == 'רמה 2']
    apps = [d for d in docs if d['group'] == 'נספחים']
    rules = []

    rx_part = re.compile(rf'(?<![\w־])({PREFIX})(חלק (\d+)(?:,? §(\d+(?:\.\d+)?))?)(?![\w־]|\.\d)')
    def part(m, cur):
        n = int(m.group(3))
        if not 1 <= n <= len(l2):
            return None
        tgt, sec = l2[n - 1], m.group(4)
        anchor = section_anchor(tgt['headings'], sec) if sec else None
        if tgt is cur:
            return (m.group(2), '#' + anchor) if anchor else None
        return m.group(2), tgt['file'] + ('#' + anchor if anchor else '')
    rules.append((rx_part, part))

    rx_app = re.compile(rf'(?<![\w־])({PREFIX})(נספח ([{HEB}])[׳\']?)(?![{HEB}])')
    # "נספח ב׳" links to the doc whose level is exactly "נספח ב׳" — not by position in the
    # group, so a generated companion page (level "נספח ב׳ · …") never takes a letter, and
    # "נספח ג׳" (a tax-form annex) stays plain text while there is no appendix ג׳.
    by_letter = {}
    for d in apps:
        lm = re.fullmatch(rf'נספח ([{HEB}])[׳\']?', d['level'].strip())
        if lm:
            by_letter.setdefault(lm.group(1), d)
    def appendix(m, cur):
        tgt = by_letter.get(m.group(3))
        if tgt is None or tgt is cur:
            return None
        return m.group(2), tgt['file']
    rules.append((rx_app, appendix))

    aliases = CFG.get('linkAliases', {})
    for phrase in sorted(aliases, key=len, reverse=True):   # longest phrase wins
        fname = aliases[phrase]
        if fname not in by_file:
            continue
        rx = re.compile(rf'(?<![\w־])({PREFIX})({re.escape(phrase)})(?![\w־])')
        def alias(m, cur, tgt=by_file[fname]):
            return None if tgt is cur else (m.group(2), tgt['file'])
        rules.append((rx, alias))
    return rules


def link_plain(text, cur, rules):
    """Link every cross-reference in a stretch of plain (unprotected) text."""
    out, pos = [], 0
    while True:
        best = None
        for rx, res in rules:
            for m in rx.finditer(text, pos):
                hit = res(m, cur)
                if hit:
                    if best is None or m.start(2) < best[0].start(2):
                        best = (m, hit)
                    break
        if not best:
            out.append(text[pos:])
            return ''.join(out)
        m, (label, target) = best
        out.append(text[pos:m.start(2)] + f'[{label}]({target})')
        pos = m.end(2)


def link_line(line, cur, rules):
    out, pos = [], 0
    for p in PROTECT.finditer(line):
        out.append(link_plain(line[pos:p.start()], cur, rules))
        out.append(p.group(0))
        pos = p.end()
    out.append(link_plain(line[pos:], cur, rules))
    return ''.join(out)


def link_body(body, cur, rules):
    """Skip fenced blocks (code, Mermaid), headings and blank lines."""
    lines, fence = body.split('\n'), None
    for i, line in enumerate(lines):
        s = line.lstrip()
        fm = re.match(r'(`{3,}|~{3,})', s)
        if fence:
            if fm and s.startswith(fence):
                fence = None
            continue
        if fm:
            fence = fm.group(1)
            continue
        if not s or re.match(r'#{1,6}\s', s):
            continue
        lines[i] = link_line(line, cur, rules)
    return '\n'.join(lines)


def nav_block(docs, i):
    parts = []
    if i:
        parts.append(f'**הקודם:** [{docs[i-1]["title"]}]({docs[i-1]["file"]})')
    parts.append(f'[{TOC_HEADING}](../README.md#{gh_slug(TOC_HEADING)})')
    if i + 1 < len(docs):
        parts.append(f'**הבא:** [{docs[i+1]["title"]}]({docs[i+1]["file"]})')
    return f'\n\n{NAV_START}\n\n---\n\n' + ' · '.join(parts) + f'\n\n{NAV_END}\n'


def update_markdown(docs):
    """Write links + nav into content/*.md and the contents list into README.md.
    Returns the names of the files that changed."""
    for d in docs:
        d['headings'] = doc_headings(d['body'])
    rules = link_rules(docs)
    changed = []
    for i, d in enumerate(docs):
        raw = read_text(d['path'])
        head = raw[:len(raw) - len(d['body'])]           # front-matter, kept byte-for-byte
        body = link_body(strip_nav(d['body']), d, rules).rstrip('\n') + nav_block(docs, i)
        if write_text(d['path'], head + body):
            changed.append(d['file'])
        d['body'] = body
    if README.exists():
        lines, group = [], None
        for d in docs:
            if d['group'] != group:
                group = d['group']
                lines.append(f'\n**{group}**\n')
            lines.append(f'- [{d["title"]}](content/{d["file"]})')
        block = (f'{TOC_START}\n## {TOC_HEADING}\n\n'
                 '> נוצר אוטומטית בכל הרצה של `python build.py` — לא לערוך ידנית. '
                 'לאתר ה־HTML: `site/index.html`.\n'
                 + '\n'.join(lines) + f'\n\n{TOC_END}')
        text = read_text(README)
        if TOC_START in text:
            text = re.sub(re.escape(TOC_START) + r'.*?' + re.escape(TOC_END),
                          lambda _: block, text, count=1, flags=re.S)
        else:                                          # first run: insert before the first "## "
            k = text.find('\n## ')
            text = (text[:k + 1] + block + '\n\n' + text[k + 1:]) if k != -1 \
                else text.rstrip('\n') + '\n\n' + block + '\n'
        if write_text(README, text):
            changed.append('README.md')
    return changed


# ---------------------------------------------------------------- rendering
def rewrite_links(soup, slugs):
    """Site links: '22-capital-gains.md#x' -> '22-capital-gains.html#x' (by slug)."""
    for a in soup.find_all('a', href=True):
        m = re.match(r'^([^/:#?]+\.md)(#.*)?$', a['href'])
        if m and m.group(1) in slugs:
            a['href'] = slugs[m.group(1)] + '.html' + (m.group(2) or '')
            a['class'] = (a.get('class') or []) + ['xref']
        elif a['href'].startswith('#'):
            a['class'] = (a.get('class') or []) + ['xref']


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


def prepare(body, slugs):
    soup = BeautifulSoup(md(strip_nav(body)), 'html.parser')
    heading_ids(soup)                       # same anchors as VS Code / GitHub
    toc = [(h.name, h.get_text(' ', strip=True), h['id']) for h in soup.find_all(['h2', 'h3'])]
    attach_captions(soup)
    has_mm = convert_mermaid(soup)
    rewrite_links(soup, slugs)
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
    changed = update_markdown(docs)         # links + nav in the .md files, README contents
    slugs = {d['file']: d['slug'] for d in docs}

    home = (f'{HEAD}<title>{CFG["siteTitle"]}</title><link rel="stylesheet" href="assets/style.css"></head>'
            f'<body>{header()}{sidebars(docs, "", [])}<main class="home-main"><section class="home-card">'
            f'<div class="home-eyebrow">COBOL · מס הכנסה · 2022</div>'
            f'<h1>תיעוד עברי נגיש<br>לתוכנית SHSHAZ22</h1>'
            f'<p>אתר סטטי, מהיר וניתן להרחבה. כל קובץ Markdown חדש בתיקיית <code>content/</code> '
            f'הופך אוטומטית לעמוד, נוסף לתפריט ונכנס לחיפוש חופשי בטקסט.</p>'
            f'<div class="home-actions"><a class="primary" href="{docs[0]["slug"]}.html">התחלת הקריאה</a>'
            f'<button class="tool-btn" data-search>חיפוש בתיעוד</button></div></section></main>'
            f'{dialog()}<script src="assets/app.js"></script></body></html>')
    write_text(SITE / 'index.html', home)

    search_index = []
    for i, d in enumerate(docs):
        body, toc, sections, has_mm = prepare(d['body'], slugs)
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
        write_text(SITE / f'{d["slug"]}.html', page)

    # A script, not JSON: the browser may load it from disk (file://), so search works offline
    # without a web server.
    write_text(SITE / 'search-index.js',
               'window.SEARCH_INDEX = ' + json.dumps(search_index, ensure_ascii=False) + ';\n')
    keep = {'index.html'} | {d['slug'] + '.html' for d in docs}
    for old in sorted(SITE.glob('*.html')):            # pages whose .md was renamed or removed
        if old.name not in keep:
            old.unlink()
            print(f'removed stale page site/{old.name}')
    if (SITE / 'search-index.json').exists():           # replaced by search-index.js
        (SITE / 'search-index.json').unlink()
    print(f'built {len(docs)} document(s):')
    for d in docs:
        print(f'  [{d["order"]:>3}] {d["group"]:<8} {d["slug"]:<28} ← {d["file"]}')
    if changed:
        print(f'links/navigation updated in {len(changed)} .md file(s): ' + ', '.join(changed))


if __name__ == '__main__':
    main()
