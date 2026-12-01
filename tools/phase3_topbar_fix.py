#!/usr/bin/env python3
"""Phase 3: on 15-17 pages per language the topbar pointed FAQ/Contact to /en/ and highlighted EN
in the language switcher. Point them at the page's own language and highlight it. ru fa fr ur es.
Idempotent. Run from the repo root."""
import glob, re
n = 0
for lang in ('ru', 'fa', 'fr', 'ur', 'es'):
    for p in glob.glob(f'{lang}/**/*.html', recursive=True):
        s = open(p, encoding='utf8').read(); t = s
        t = re.sub(r'(<nav class="links">.*?</nav>)',
                   lambda m: m.group(1).replace('href="/en/faq/"', f'href="/{lang}/faq/"').replace('href="/en/contact/"', f'href="/{lang}/contact/"'),
                   t, count=1, flags=re.S)
        def langs(m):
            b = m.group(0)
            if 'class="on" href="/en/' not in b: return b
            b = b.replace('class="on" href="/en/', 'class="" href="/en/', 1)
            return re.sub(r'class="" (href="/%s/[^"]*" hreflang="%s")' % (lang, lang), r'class="on" \1', b, count=1)
        t = re.sub(r'<div class="langs">.*?</div>', langs, t, count=1, flags=re.S)
        if t != s: open(p, 'w', encoding='utf8').write(t); n += 1
print(n, 'files')
