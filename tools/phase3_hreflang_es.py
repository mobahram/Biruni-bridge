#!/usr/bin/env python3
"""Phase 3: one /es/ tree serves Spain and Latin America.
Adds es-ES and es-419 alternates (same /es/ URL) right after every existing hreflang="es"
alternate, in HTML <head> and in sitemap.xml. Idempotent. Run from the repo root."""
import glob, re
raise SystemExit("Retired 2026-12-12: es-ES and es-419 repeated the /es/ URL under three codes (Ahrefs: hreflang invalid, page referenced for more than one language). Keep a single hreflang=\"es\".")
LINK = re.compile(r'(<link rel="alternate" hreflang="es" href="([^"]+)">)(?!\s*<link rel="alternate" hreflang="es-ES")')
XLINK = re.compile(r'(<xhtml:link rel="alternate" hreflang="es" href="([^"]+)"/>)(?!<xhtml:link rel="alternate" hreflang="es-ES")')
n = 0
for p in glob.glob('**/*.html', recursive=True):
    if p.startswith('tools'): continue
    s = open(p, encoding='utf8').read()
    def rep(m):
        ws = ''
        return (m.group(1) + ws + '<link rel="alternate" hreflang="es-ES" href="%s">' % m.group(2)
                + ws + '<link rel="alternate" hreflang="es-419" href="%s">' % m.group(2))
    t = LINK.sub(rep, s)
    if t != s:
        open(p, 'w', encoding='utf8').write(t); n += 1
s = open('sitemap.xml', encoding='utf8').read()
t = XLINK.sub(lambda m: m.group(1) + '<xhtml:link rel="alternate" hreflang="es-ES" href="%s"/>' % m.group(2)
              + '<xhtml:link rel="alternate" hreflang="es-419" href="%s"/>' % m.group(2), s)
open('sitemap.xml', 'w', encoding='utf8').write(t)
print(n, 'html files;', t.count('hreflang="es-419"'), 'sitemap es-419 alternates')
