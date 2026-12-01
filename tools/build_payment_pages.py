#!/usr/bin/env python3
"""Phase 3: build /ru/how-to-pay/ and /fa/how-to-pay/ from the chrome of the same language's
international-insurance page (head, topbar, header, contact form, certificates, footer).
Copy lives in tools/payment_pages_data.py. Run from the repo root: python3 tools/build_payment_pages.py"""
import html, json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from payment_pages_data import PAGES, SLUG, DATE
BASE = 'https://birunibridge.com'
BUILT = list(PAGES)
ALL = [('ar', 'ar'), ('en', 'en'), ('ru', 'ru'), ('es', 'es'), ('fr', 'fr'), ('ur', 'ur'), ('fa', 'fa'), ('tr', 'tr'), ('pt', 'pt-BR')]
E = lambda x: html.escape(x, quote=True)
WA_RX = re.compile(r'https://wa\.me/905368425597\?text=[^"\']+')

def url(lang): return f'{BASE}/{lang}/{SLUG}/'
def wa(lang, name):
    P = PAGES[lang]
    return 'https://wa.me/905368425597?text=' + urllib.parse.quote(f"{P['hello']} (Biruni Bridge) – {name}: {P['line']}", safe='()')

def build(lang):
    P = PAGES[lang]; src = f'{lang}/international-insurance/index.html'
    s = open(src, encoding='utf8').read()
    svg = lambda rx, i=0: re.findall(rx, s, re.S)[i]
    chev = svg(r'<div class="crumbs"><a [^>]*>[^<]*</a>(<svg.*?</svg>)')
    pill = svg(r'<span class="pill">(<svg.*?</svg>)')
    check = svg(r'<ul class="checks"><li>(<svg.*?</svg>)')
    btn_wa = svg(r'<a class="btn white lg"[^>]*>(<svg.*?</svg>)')
    btn_wa2 = svg(r'<a class="btn outline-w lg"[^>]*>(<svg.*?</svg>)')
    eyebrow = svg(r'<span class="eyebrow">(<svg.*?</svg>)')
    routes = re.findall(r'<span class="icb(?: soft)?">(<svg.*?</svg>)</span><h3>', s, re.S)
    step_svgs = re.findall(r'<div class="n">(<svg.*?</svg>)<i>', s, re.S)
    summ = svg(r'<summary>[^<]*(<svg.*?</svg>)</summary>')
    name = P['h1'].rstrip('?؟')
    w = wa(lang, name)

    # ---- head
    alts = ''.join(f'<link rel="alternate" hreflang="{lg}" href="{url(lg)}">' for lg in BUILT) + \
           f'<link rel="alternate" hreflang="x-default" href="{url("ru")}">'
    s = re.sub(r'<title>.*?</title>', f'<title>{E(P["title"])}</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta content="[^"]*" name="description"/>', f'<meta content="{E(P["desc"])}" name="description"/>', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">(?:<link rel="alternate" hreflang="[^"]*" href="[^"]*">)+',
               f'<link rel="canonical" href="{url(lang)}">' + alts, s, count=1)
    s = re.sub(r'<meta content="[^"]*" property="og:title"/>', f'<meta content="{E(P["title"])}" property="og:title"/>', s, count=1)
    s = re.sub(r'<meta content="[^"]*" property="og:description"/>', f'<meta content="{E(P["desc"])}" property="og:description"/>', s, count=1)
    s = re.sub(r'<meta content="[^"]*" property="og:url"/>', f'<meta content="{url(lang)}" property="og:url"/>', s, count=1)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url(lang) + "#webpage", "url": url(lang), "name": P['title'].split(' | ')[0],
         "description": P['desc'], "inLanguage": lang, "isPartOf": {"@id": f"{BASE}/#website"},
         "about": {"@id": f"{BASE}/#hospital"}, "datePublished": DATE, "dateModified": DATE},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": P['home'], "item": f"{BASE}/{lang}/"},
            {"@type": "ListItem", "position": 2, "name": P['crumb_parent'][1], "item": BASE + P['crumb_parent'][0]},
            {"@type": "ListItem", "position": 3, "name": P['crumb'], "item": url(lang)}]},
        {"@type": "FAQPage", "@id": url(lang) + "#faq", "inLanguage": lang, "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in P['faq']]}]}
    s = s.replace('</head>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':')) + '</script></head>', 1)

    # ---- language switcher: this page where it exists, insurance page elsewhere
    def langs(m):
        b = m.group(0)
        for lg, code in ALL:
            target = f'/{lg}/{SLUG}/' if lg in BUILT else f'/{lg}/international-insurance/'
            b = re.sub(r'href="/%s/[^"]*"( hreflang="%s")' % (lg, re.escape(code)), f'href="{target}"\\1', b)
        return b
    s = re.sub(r'<div class="langs">.*?</div>', langs, s, count=1, flags=re.S)

    # ---- main
    li = ''.join(f'<li>{check}<span>{E(c)}</span></li>' for c in P['checks'])
    rt = ''.join(f'<div class="route{" main" if i == 0 else ""}"><span class="icb{"" if i == 0 else " soft"}">{routes[i]}</span><h3>{E(h)}</h3><p>{E(p)}</p></div>'
                 for i, (h, p) in enumerate(P['routes']))
    st = ''.join(f'<div class="step"><div class="n">{step_svgs[i]}<i>{i + 1}</i></div><h4>{E(h)}</h4><p>{E(p)}</p></div>' for i, (h, p) in enumerate(P['steps']))
    fq = ''.join(f'<details{" open" if i == 0 else ""}><summary>{E(q)}{summ}</summary><p>{E(a)}</p></details>' for i, (q, a) in enumerate(P['faq']))
    mo = P['more']
    main = (f'<main><section class="phero"><div class="wrap"><div class="crumbs"><a href="/{lang}/">{E(P["home"])}</a>{chev}'
            f'<a href="{P["crumb_parent"][0]}">{E(P["crumb_parent"][1])}</a>{chev}<b>{E(P["crumb"])}</b></div><div class="phg"><div>'
            f'<span class="pill">{pill}{E(P["pill"])}</span><h1>{E(P["h1"])}</h1><p class="sub">{E(P["sub"])}</p><ul class="checks">{li}</ul>'
            f'<div class="ctas"><a class="btn white lg" data-wa href="{w}">{btn_wa}{E(P["cta"])}</a>'
            f'<a class="btn outline-w lg" data-wa="" href="{w}">{btn_wa2}{E(P["cta2"])}</a></div></div>'
            f'<div class="ph-r"><img alt="{E(P["crumb"])}" src="/assets/img/lobby.jpg"/></div></div></div></section>'
            f'<section class="s"><div class="wrap"><div class="shead c"><span class="eyebrow">{eyebrow}{E(P["routes_eyebrow"])}</span><h2>{P["routes_h2"]}</h2></div><div class="routes">{rt}</div></div></section>'
            f'<section class="s alt"><div class="wrap"><div class="shead c"><span class="eyebrow">{eyebrow}{E(P["steps_eyebrow"])}</span><h2>{E(P["steps_h2"])}</h2></div><div class="journey n4">{st}</div></div></section>'
            f'<section class="s"><div class="wrap"><div class="shead c"><span class="eyebrow">{eyebrow}{E(P["faq_eyebrow"])}</span><h2>{E(P["faq_h2"])}</h2></div><div class="faq">{fq}</div>'
            f'<p class="note" style="text-align:center;margin-top:14px">{E(mo[0])}<a href="{mo[1]}">{E(mo[2])}</a></p>'
            f'<p class="note" style="text-align:center">{P["updated"]}</p></div></section>')
    a = s.find('<main>'); b = s.find('<section class="s alt" id="contact">')
    s = s[:a] + main + s[b:]
    # contact section: own heading, no disclaimer box, form source
    c0 = s.find('<section class="s alt" id="contact">'); c1 = s.find('<div class="fcard" id="form">')
    sec = s[c0:c1]
    sec = re.sub(r'(<span class="eyebrow">(?:<svg.*?</svg>)?)[^<]*(</span><h2>)[^<]*(</h2><p class="lead"[^>]*>)[^<]*(</p>)',
                 lambda m: m.group(1) + E(P['final_eyebrow']) + m.group(2) + E(P['final_h2']) + m.group(3) + E(P['final_lead']) + m.group(4), sec, count=1, flags=re.S)
    sec = re.sub(r'<div class="disc">.*?</div>', '', sec, count=1, flags=re.S)
    s = s[:c0] + sec + s[c1:]
    s = s.replace('name="source_page" type="hidden" value="international-insurance"', f'name="source_page" type="hidden" value="{SLUG}"')
    # every WhatsApp prefill names this page
    s = WA_RX.sub(w, s)
    os.makedirs(f'{lang}/{SLUG}', exist_ok=True)
    open(f'{lang}/{SLUG}/index.html', 'w', encoding='utf8').write(s)
    print(f'{lang}/{SLUG}/index.html')

def sitemap():
    p = 'sitemap.xml'; s = open(p, encoding='utf8').read()
    s = re.sub(r'<url><loc>%s/[a-z]{2}/%s/</loc>.*?</url>\n?' % (re.escape(BASE), SLUG), '', s, flags=re.S)
    alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{lg}" href="{url(lg)}"/>' for lg in BUILT) + \
           f'<xhtml:link rel="alternate" hreflang="x-default" href="{url("ru")}"/>'
    for lang in BUILT:
        entry = f'<url><loc>{url(lang)}</loc><lastmod>{DATE}</lastmod>{alts}</url>\n'
        anchor = re.search(r'<url><loc>%s/%s/international-insurance/</loc>.*?</url>\n' % (re.escape(BASE), lang), s, re.S)
        s = s[:anchor.end()] + entry + s[anchor.end():]
    open(p, 'w', encoding='utf8').write(s)

if __name__ == '__main__':
    for lg in BUILT: build(lg)
    sitemap()
