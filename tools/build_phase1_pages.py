#!/usr/bin/env python3
"""Build Phase 1 decision pages (ar + en) from the live CAR-T page chrome.
Run from the repo root: python3 tools/build_phase1_pages.py
Copy lives in tools/phase1_ar.py and tools/phase1_en.py."""
import html, json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
import phase1_ar, phase1_en, phase1_ru

BASE = 'https://birunibridge.com'
DATE, DATE_AR, DATE_EN = '2026-12-01', '1 ديسمبر 2026', '1 December 2026'
LANGS_ALL = [('ar', 'ar', 'AR'), ('en', 'en', 'EN'), ('ru', 'ru', 'RU'), ('es', 'es', 'ES'), ('fr', 'fr', 'FR'),
             ('ur', 'ur', 'UR'), ('fa', 'fa', 'FA'), ('tr', 'tr', 'TR'), ('pt', 'pt-BR', 'PT')]
BUILT = ['ar', 'en', 'ru']
CONTENT = {'ar': phase1_ar.PAGES, 'en': phase1_en.PAGES, 'ru': phase1_ru.PAGES}
REMOVED = ['car-t-bmt-cost-turkey']  # replaced by car-t-cost-turkey and bone-marrow-transplant-cost-turkey (never live)

def langs_for(slug):
    return [lg for lg in BUILT if slug in CONTENT[lg]]

# parent crumb, hero image, fallback page for languages without this page
META = {
  'is-car-t-available-in-turkey': ('cellular-therapy', '/assets/img/cell.jpg', 'car-t-cell-therapy-turkey'),
  'car-t-cost-turkey': ('cellular-therapy', '/assets/img/tablet.jpg', 'car-t-cell-therapy-turkey'),
  'bone-marrow-transplant-cost-turkey': ('bone-marrow-transplant', '/assets/img/tablet.jpg', 'bone-marrow-transplant-turkey'),
  'car-t-vs-bmt-vs-chemotherapy': ('hematology', '/assets/img/lab_microscope.jpg', 'car-t-cell-therapy-turkey'),
  'car-t-treatment-journey-turkey': ('cellular-therapy', '/assets/img/fac/room-1600.webp', 'car-t-cell-therapy-turkey'),
  'car-t-side-effects-crs-icans': ('cellular-therapy', '/assets/img/fac/icu-1600.webp', 'car-t-cell-therapy-turkey'),
  'hla-matching-bone-marrow-donor': ('bone-marrow-transplant', '/assets/img/lab_microscope.jpg', 'bone-marrow-transplant-turkey'),
  'pediatric-bone-marrow-transplant-turkey': ('bone-marrow-transplant', '/assets/img/fac/child-exam.webp', 'bone-marrow-transplant-turkey'),
  'second-opinion-turkey': ('patient-journey', '/assets/img/petct.jpg', 'patient-journey'),
  'patients-from-saudi-arabia': ('patient-journey', '/assets/img/airport.jpg', 'patient-journey'),
  'patients-from-libya': ('patient-journey', '/assets/img/istanbul.jpg', 'patient-journey'),
  'patients-from-kenya': ('patient-journey', '/assets/img/airport.jpg', 'patient-journey'),
}
PARENTS = {
  'ar': {'cellular-therapy': ('/ar/medical-centers/cellular-therapy/', 'العلاج الخلوي وCAR-T', True),
         'hematology': ('/ar/medical-centers/hematology/', 'مركز أمراض الدم', True),
         'bone-marrow-transplant': ('/ar/medical-centers/bone-marrow-transplant/', 'زراعة نخاع العظم', True),
         'patient-journey': ('/ar/patient-journey/', 'رحلة المريض', False)},
  'en': {'cellular-therapy': ('/en/medical-centers/cellular-therapy/', 'Cellular therapy and CAR-T', True),
         'hematology': ('/en/medical-centers/hematology/', 'Hematology center', True),
         'bone-marrow-transplant': ('/en/medical-centers/bone-marrow-transplant/', 'Bone marrow transplant', True),
         'patient-journey': ('/en/patient-journey/', 'Patient journey', False)},
  'ru': {'cellular-therapy': ('/ru/medical-centers/cellular-therapy/', 'Клеточная терапия и CAR-T', True),
         'hematology': ('/ru/medical-centers/hematology/', 'Центр гематологии', True),
         'bone-marrow-transplant': ('/ru/medical-centers/bone-marrow-transplant/', 'Трансплантация костного мозга', True),
         'patient-journey': ('/ru/patient-journey/', 'Путь пациента', False)},
}
EXISTING = {
  'ar': {'car-t-cell-therapy-turkey': 'العلاج بخلايا CAR-T في تركيا', 'bone-marrow-transplant-turkey': 'زراعة نخاع العظم في تركيا', 'cancer-treatment-turkey': 'علاج السرطان في تركيا'},
  'en': {'car-t-cell-therapy-turkey': 'CAR-T cell therapy in Turkey', 'bone-marrow-transplant-turkey': 'Bone marrow transplant in Turkey', 'cancer-treatment-turkey': 'Cancer treatment in Turkey'},
  'ru': {'car-t-cell-therapy-turkey': 'CAR-T терапия в Турции', 'bone-marrow-transplant-turkey': 'Трансплантация костного мозга в Турции', 'cancer-treatment-turkey': 'Лечение рака в Турции'},
}
L = {
  'ar': dict(home='الرئيسية', centers='المراكز الطبية', pill='دليل القرار', cta='تواصل مع فريق بيروني', wa='واتساب',
             attr='أعدّته بيروني بريدج بالتنسيق مع فريق مستشفى بيروني. آخر تحديث: <time datetime="%s">%s</time>.' % (DATE, DATE_AR),
             src='المصادر', spec='التخصصات المعنية', spec_p='يراجع ملفك التخصص المعني في مستشفى جامعة بيروني، ونحن في بيروني بريدج ننسّق هذه المراجعة.',
             spec_note='يحدد فريق المستشفى الطبيب المعالج بعد مراجعة تقاريرك، ونشارك بياناته معك أثناء التنسيق.',
             rel='صفحات ذات صلة', hello='مرحباً', line='أريد الاستفسار', brand='بيروني بريدج', locale='ar_AR', form='تواصل مع فريق بيروني'),
  'en': dict(home='Home', centers='Medical Centers', pill='Decision guide', cta='Contact the Biruni team', wa='WhatsApp',
             attr='Prepared by Biruni Bridge in coordination with the Biruni Hospital team. Last updated <time datetime="%s">%s</time>.' % (DATE, DATE_EN),
             src='Sources', spec='Specialties involved', spec_p='Your file is reviewed by the relevant specialty at Biruni University Hospital, and we at Biruni Bridge coordinate that review.',
             spec_note='The hospital team assigns your treating physician after reviewing your reports, and we share their details with you during coordination.',
             rel='Related pages', hello='Hello', line="I'd like to ask about…", brand='Biruni Bridge', locale='en_US', form='Contact the Biruni team'),
  'ru': dict(home='Главная', centers='Медицинские центры', pill='Руководство для решения', cta='Свяжитесь с командой Бируни', wa='WhatsApp',
             attr='Подготовлено Biruni Bridge в координации с командой больницы Бируни. Последнее обновление: <time datetime="%s">%s</time>.' % (DATE, '1 декабря 2026'),
             src='Источники', spec='Задействованные специальности', spec_p='Ваши документы рассматривает профильная специальность больницы Университета Бируни, а мы в Biruni Bridge координируем этот процесс.',
             spec_note='Лечащего врача назначает команда больницы после изучения ваших документов, и мы сообщаем вам его данные в ходе координации.',
             rel='Связанные страницы', hello='Здравствуйте', line='Хочу уточнить информацию', brand='Biruni Bridge', locale='ru_RU', form='Свяжитесь с командой Бируни'),
}

def plain(h):
    t = re.sub(r'<li>', ' ', h)
    t = re.sub(r'<[^>]+>', '', t)
    return re.sub(r'\s+', ' ', html.unescape(t)).strip()

def tmpl(lang):
    s = open(f'{lang}/car-t-cell-therapy-turkey/index.html', encoding='utf-8').read()
    t = {}
    t['head_pre'] = s[:s.find('<title>')]
    a = s.find('<link rel="icon"'); b = s.find('<script type="application/ld+json">', a)
    t['icons'] = s[a:b]
    t['org'] = [m.group(0) for m in re.finditer(r'<script type="application/ld\+json">.*?</script>', s, re.S) if '"MedicalOrganization"' in m.group(0)][0]
    last = [m.end() for m in re.finditer(r'<script type="application/ld\+json">.*?</script>', s, re.S)][-1]
    t['head_post'] = s[last:s.find('</head>')]
    t['body_pre'] = s[s.find('</head>'):s.find('<nav class="crumbs"')]
    t['tail'] = s[s.find('<aside class="side">'):]
    t['chev'] = re.search(r'<nav class="crumbs"[^>]*><a [^>]*>[^<]*</a>(<svg.*?</svg>)', s).group(1)
    m = re.search(r'<span class="pill">(<svg.*?</svg>)', s); t['pill_svg'] = m.group(1) if m else ''
    m = re.search(r'<a class="btn white" href="#form">(<svg.*?</svg>)', s); t['up_svg'] = m.group(1) if m else ''
    m = re.search(r'(<svg class="ico wa-g".*?</svg>)', s, re.S); t['wa_svg'] = m.group(1) if m else ''
    m = re.search(r'<a class="more qa-top" href="[^"]*">(<svg.*?</svg>).*?(<svg.*?</svg>)</a>', s); t['qa_svg1'], t['qa_svg2'] = (m.group(1), m.group(2)) if m else ('', '')
    m = re.search(r'<summary>[^<]*(<svg.*?</svg>)</summary>', s); t['sum_svg'] = m.group(1) if m else ''
    return t

AR_T = tmpl('ar')
EN_T = tmpl('en')
if not EN_T['sum_svg']:
    EN_T['sum_svg'] = AR_T['sum_svg']
RU_T = tmpl('ru')
for _k in ('qa_svg1', 'qa_svg2', 'sum_svg', 'pill_svg', 'up_svg', 'wa_svg'):
    if not RU_T[_k]:
        RU_T[_k] = EN_T[_k]
T = {'ar': AR_T, 'en': EN_T, 'ru': RU_T}

def wa_href(lang, name):
    msg = L[lang]['hello'] + ' (Biruni Bridge) – ' + name + ': ' + L[lang]['line']
    return 'https://wa.me/905368425597?text=' + urllib.parse.quote(msg, safe='()')

def page_name(title):
    return re.split(r'\s*\|\s*', title)[0].strip()

def build(lang, slug, p):
    t, l = T[lang], L[lang]
    parent_key, img, fallback = META[slug]
    img = p.get('img', img)
    url = f'{BASE}/{lang}/{slug}/'
    wa = wa_href(lang, page_name(p['title']))
    esc = lambda x: html.escape(x, quote=True)
    # head
    alts = ''.join(f'<link rel="alternate" hreflang="{lg}" href="{BASE}/{lg}/{slug}/">' for lg in langs_for(slug))
    alts += f'<link rel="alternate" hreflang="x-default" href="{BASE}/en/{slug}/">'
    faqs = [s for s in p['sections'] if s.get('faq')]
    ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "@id": url + '#faq',
              "mainEntity": [{"@type": "Question", "name": plain(s['h']), "acceptedAnswer": {"@type": "Answer", "text": plain(s['b'])}} for s in faqs]}
    purl, pname, under_centers = PARENTS[lang][parent_key]
    crumbs = [(l['home'], f'/{lang}/')]
    if under_centers: crumbs.append((l['centers'], f'/{lang}/medical-centers/'))
    crumbs.append((pname, purl)); crumbs.append((p['crumb'], f'/{lang}/{slug}/'))
    ld_bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "@id": url + '#breadcrumb',
             "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(crumbs)]}
    cites = []
    for sline in p['sources']:
        m = re.search(r'href="([^"]+)"', sline)
        cites.append({"@type": "CreativeWork", "name": plain(sline), **({"url": m.group(1)} if m else {})})
    ld_page = {"@context": "https://schema.org", "@type": "MedicalWebPage", "@id": url + '#webpage', "url": url, "name": plain(p['h1']),
               "description": p['meta'], "inLanguage": lang, "mainEntity": {"@id": url + '#faq'}, "breadcrumb": {"@id": url + '#breadcrumb'},
               "publisher": {"@id": "https://birunibridge.com/#hospital"}, "medicalSpecialty": ["https://schema.org/Hematologic", "https://schema.org/Oncologic"],
               "dateModified": DATE, "datePublished": DATE, "citation": cites}
    ld = lambda d: '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '</script>'
    head = (t['head_pre'] + f'<title>{esc(p["title"])}</title><meta name="description" content="{esc(p["meta"])}">\n\n'
            f'<link rel="canonical" href="{url}">{alts}<meta property="og:type" content="article"><meta property="og:site_name" content="Biruni Bridge">'
            f'<meta property="og:title" content="{esc(p["title"])}"><meta property="og:description" content="{esc(p["meta"])}"><meta property="og:url" content="{url}">'
            f'<meta property="og:locale" content="{l["locale"]}"><meta property="article:published_time" content="{DATE}"><meta property="og:image" content="{BASE}{img}"><meta name="twitter:card" content="summary_large_image">\n'
            + t['icons'] + ld(ld_faq) + ld(ld_page) + ld(ld_bc) + t['org'] + t['head_post'])
    # body chrome
    body = t['body_pre']
    langs = '<div class="langs">' + ''.join(
        f'<a class="{"on" if lg == lang else ""}" href="/{lg}/{slug if lg in langs_for(slug) else fallback}/" hreflang="{hl}" lang="{hl}">{lab}</a>'
        for lg, hl, lab in LANGS_ALL) + '</div>'
    body = re.sub(r'<div class="langs">.*?</div>', langs, body, count=1, flags=re.S)
    crumb_html = '<nav class="crumbs" aria-label="breadcrumb">' + t['chev'].join(
        [f'<a href="{u}">{n}</a>' for n, u in crumbs[:-1]] + [f'<b>{crumbs[-1][0]}</b>']) + '</nav>'
    hero = (f'<div class="lp"><div><div class="lp-hero"><img src="{img}" alt=""><div class="tx"><span class="pill">{t["pill_svg"]}{l["pill"]}</span>'
            f'<h1>{p["h1"]}</h1><p>{p["lead"]}</p><p>{l["attr"]}</p><div class="ctas"><a class="btn white" href="#form">{t["up_svg"]}{l["cta"]}</a>'
            f'<a class="btn outline-w" href="{wa}" data-wa>{t["wa_svg"]}{l["wa"]}</a></div></div></div>'
            f'<a class="more qa-top" href="{purl}">{t["qa_svg1"]}{pname}{t["qa_svg2"]}</a>')
    qa = '<div class="qa">' + ''.join(f'<h2 id="q{i + 1}">{s["h"]}</h2>{s["b"]}' for i, s in enumerate(p['sections'])) + '</div>'
    ctas = (f'<div class="ctas" style="margin-top:22px"><a class="btn lg" href="#form">{t["up_svg"]}{l["cta"]}</a>'
            f'<a class="btn ghost lg" href="{wa}" data-wa>{t["wa_svg"]}{l["wa"]}</a></div>')
    src = (f'<div class="legaltext">\n<details class="src-box">\n<summary>{l["src"]}{t["sum_svg"]}</summary>\n<ul>'
           + ''.join(f'<li>{x}</li>' for x in p['sources']) + '</ul>\n</details>\n</div>')
    spec = (f'<div class="specblock"><h2>{l["spec"]}</h2><p>{l["spec_p"]}</p><div class="chips">' + ''.join(f'<span class="chip">{c}</span>' for c in p['chips'])
            + f'</div><p class="note">{l["spec_note"]}</p></div>')
    rel = []
    for r in p['related']:
        if r.startswith('/'):
            u, n = r.split('|'); rel.append((u, n))
        elif r in EXISTING[lang]:
            rel.append((f'/{lang}/{r}/', EXISTING[lang][r]))
        else:
            rel.append((f'/{lang}/{r}/', CONTENT[lang][r]['crumb']))
    rel.append(('#form', l['form']))
    relh = f'\n<h2>{l["rel"]}</h2>\n<div class="qa-rel">' + ''.join(f'<a href="{u}">{n}</a>' for u, n in rel) + '</div>\n'
    tail = t['tail']
    body = body + '<main><div class="wrap">' if '<main>' not in body else body
    out = head + body + crumb_html + hero + qa + ctas + src + spec + relh + '</div>' + tail
    out = re.sub(r'https://wa\.me/905368425597\?text=[^"]+', wa, out)
    return out

def main():
    written = []
    import shutil
    for old in REMOVED:
        for lang in BUILT:
            if os.path.isdir(f'{lang}/{old}'):
                shutil.rmtree(f'{lang}/{old}')
    for lang in BUILT:
        for slug, p in CONTENT[lang].items():
            d = f'{lang}/{slug}'
            os.makedirs(d, exist_ok=True)
            open(f'{d}/index.html', 'w', encoding='utf-8').write(build(lang, slug, p))
            written.append(d)
    # sitemap
    sm = open('sitemap.xml', encoding='utf-8').read()
    for old in REMOVED:
        sm = re.sub(r'<url><loc>' + re.escape(BASE) + r'/[a-z]{2}/' + re.escape(old) + r'/</loc>.*?</url>\n?', '', sm)
    for slug in CONTENT['ar']:
        for lang in langs_for(slug):
            loc = f'{BASE}/{lang}/{slug}/'
            sm = re.sub(r'<url><loc>' + re.escape(loc) + r'</loc>.*?</url>\n?', '', sm)
            links = ''.join(f'<xhtml:link rel="alternate" hreflang="{lg}" href="{BASE}/{lg}/{slug}/"/>' for lg in langs_for(slug))
            links += f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE}/en/{slug}/"/>'
            entry = f'<url><loc>{loc}</loc><lastmod>{DATE}</lastmod>{links}</url>\n'
            # insert after the CAR-T hub group (keeps the end of the file free for other open PRs)
            anchor = [m.end() for m in re.finditer(r'<url><loc>[^<]*/car-t-cell-therapy-turkey/</loc>.*?</url>\n', sm)][-1]
            sm = sm[:anchor] + entry + sm[anchor:]
    open('sitemap.xml', 'w', encoding='utf-8').write(sm)
    print('\n'.join(written))

if __name__ == '__main__':
    main()
