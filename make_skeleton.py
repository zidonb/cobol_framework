import shutil, zipfile, json, pathlib

root = pathlib.Path('.').resolve()
dest = root.parent / 'cobol-doc-framework-skeleton'
if dest.exists(): shutil.rmtree(dest)
dest.mkdir()

# reusable, program-agnostic parts
for f in ['build.py', 'requirements.txt', 'README.md']:
    if (root / f).exists(): shutil.copy2(root / f, dest / f)
for d in ['assets', 'tools']:
    if (root / d).exists():
        shutil.copytree(root / d, dest / d, ignore=shutil.ignore_patterns('callgraph.json'))

# generic config
cfg = {"siteTitle": "תיעוד — <שם התוכנית>", "siteSubtitle": "מדריך בעברית לתוכנית COBOL"}
if (root / 'config.json').exists():
    try: cfg = {**json.load(open(root / 'config.json', encoding='utf-8')), **cfg}
    except Exception: pass
json.dump(cfg, open(dest / 'config.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

# empty content/ and source/ with placeholders
(dest / 'content').mkdir()
(dest / 'content' / 'README.txt').write_text('הניחו כאן קובצי .md של התיעוד, ואז הריצו: python build.py\n', encoding='utf-8')
(dest / 'source').mkdir()
(dest / 'source' / 'README.txt').write_text('הניחו כאן את קובץ המקור של ה-COBOL (למשל PROGRAM.TXT) עבור tools/analyze.py\n', encoding='utf-8')

# zip it (one level up, so it never includes itself)
zpath = root.parent / 'cobol-doc-framework-skeleton.zip'
if zpath.exists(): zpath.unlink()
with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
    for p in dest.rglob('*'):
        z.write(p, p.relative_to(dest.parent))
print('Created:', zpath)