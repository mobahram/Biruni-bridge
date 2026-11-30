#!/usr/bin/env python3
"""Rule and link checks for Phase 2. Run from the repo root: python3 tools/phase2_check.py"""
import glob, html, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import phase2_trust as T

issues, pre = [], []
def orig(p):
    r = subprocess.run(['git', 'show', f'origin/main:{p}'], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ''
def bad(p, msg, needle=None):
    if needle and needle in orig(p): pre.append(f'{p}: {msg} (already on main)')
    else: issues.append(f'{p}: {msg}')

def text_nodes(fragment):
    fragment = re.sub(r'<(script|style|svg|form)\b.*?</\1>', ' ', fragment, flags=re.S)
    fragment = re.sub(r'<details class="src-box">.*?</details>', ' ', fragment, flags=re.S)
    return html.unescape(re.sub(r'<[^>]+>', ' ', fragment))

changed = set(subprocess.run(['git', 'diff', '--name-only', 'origin/main'], capture_output=True, text=True).stdout.split())
changed |= set(subprocess.run(['git', 'ls-files', '--others', '--exclude-standard'], capture_output=True, text=True).stdout.split())
pages = sorted(p for p in changed if p.endswith('.html') and os.path.exists(p))
NEW_COPY = ['en/car-t-cell-therapy-turkey/index.html', 'ar/how-we-review-cases/index.html', 'en/how-we-review-cases/index.html']

FORBID = re.compile(r'Ac[ıi]badem|cheapest|discount|guaranteed|guarantee|مضمون|نضمن|أرخص|خصم|\b50\s*%|٥٠٪|ماذا نعرف وما لا نعرف|reviewedBy', re.I)
HOSP = re.compile(r'549\s*648\s*55\s*11|905496485511|birunihospital\.com')
HEDGE = re.compile(r'General information only|not medical advice|not a diagnosis or treatment recommendation|cannot be guaranteed|class="disc"', re.I)
for p in pages:
    s = T.rd(p)
    main = s[s.find('<main'):s.find('</main>')] if '<main' in s else s
    txt = text_nodes(main)
    m = FORBID.search(s if 'reviewedBy' in s else txt)
    if m: bad(p, f'forbidden term: {m.group(0)}', m.group(0))
    if HOSP.search(s): bad(p, 'hospital contact detail', HOSP.search(s).group(0))
    if '!' in txt: bad(p, 'exclamation mark in main text')
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try: json.loads(b)
        except Exception as e: bad(p, f'invalid JSON-LD: {e}')
    sec = main
    if p not in NEW_COPY:
        sec = ''.join(re.findall(r'<!--p2-doctors-->.*?<!--/p2-doctors-->', main, re.S)) + ''.join(re.findall(r'<p class="[^"]*p2-attr[^"]*">.*?</p>', main, re.S))
    t2 = re.sub(r'https?://\S+', ' ', text_nodes(sec))
    for w in re.findall(r'\b[\wÀ-ÿ]+-[\wÀ-ÿ]+\b', t2):
        a, b = w.split('-', 1)
        a = re.sub(r'^[\u0600-\u06FF]+', '', a)
        if re.fullmatch(r'[A-Z0-9]+', a) and re.fullmatch(r'[A-Z0-9]+', b): continue   # CAR-T, PD-1, B-ALL
        bad(p, f'hyphenated word: {w}', w)
    if p in NEW_COPY:
        if HEDGE.search(main): bad(p, f'disclaimer or hedging: {HEDGE.search(main).group(0)}')
        title = html.unescape(re.search(r'<title>(.*?)</title>', s, re.S).group(1))
        desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s).group(1))
        if len(title) > 62: bad(p, f'title {len(title)} chars')
        if not 140 <= len(desc) <= 155: bad(p, f'meta {len(desc)} chars')
        for need in ('"FAQPage"', '"BreadcrumbList"', 'hreflang="x-default"', '"dateModified"'):
            if need not in s: bad(p, f'missing {need}')

# every medical page: attribution + visible date + dateModified
for lang, slug, p in T.medical_pages():
    s = T.rd(p); main = s[s.find('<main'):s.find('</main>')]
    if not re.search('(?:' + T.ATTR_KEY[lang] + r')[^<]{0,260}<time ', main): bad(p, 'attribution with last updated date missing')
    if '"dateModified"' not in s: bad(p, 'dateModified missing')
    if main.count('p2-attr') > 1: bad(p, 'duplicate attribution')

# links: internal hrefs, doctor anchors, hreflang targets
ids_cache = {}
def ids(path):
    if path not in ids_cache: ids_cache[path] = set(re.findall(r'''\bid=["']([^"']+)["']''', T.rd(path)))
    return ids_cache[path]
def target(u):
    u = u.split('?')[0]
    path, _, frag = u.partition('#')
    if path.endswith('/'): f = path.lstrip('/') + 'index.html'
    else: f = path.lstrip('/')
    return f, frag
broken = set()
for p in glob.glob('**/*.html', recursive=True):
    if p.startswith(('node_modules', 'tools')): continue
    s = T.rd(p)
    for u in re.findall(r'''href=["'](/[^"'#?][^"']*|/)["']''', s) + re.findall(r'hreflang="[^"]+" href="https://birunibridge\.com(/[^"]*)"', s):
        f, frag = target(u)
        if f == 'index.html' or f.startswith(('assets/', 'files/', 'media/')) and os.path.exists(f): continue
        if not os.path.exists(f): broken.add((p, u)); continue
        if frag and '/doctors/' in u and frag not in ids(f): broken.add((p, u))
for p, u in sorted(broken): bad(p, f'broken link {u}')

print('\n'.join(issues) if issues else 'OK')
if pre: print('pre-existing on main (not changed here):\n  ' + '\n  '.join(sorted(set(pre))))
print(len(pages), 'changed pages checked;', len(issues), 'issues')
sys.exit(1 if issues else 0)
