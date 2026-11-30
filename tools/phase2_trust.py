#!/usr/bin/env python3
"""Phase 2 (trust and evidence) for birunibridge.com. Run from the repo root: python3 tools/phase2_trust.py
Idempotent. Order matters because the Phase 1 and cost builders copy chrome from live pages:
 1. English CAR-T hub brought to parity with the Arabic page (tools/phase2_cart_en.py)
 2. Footer link to /{ar,en}/how-we-review-cases/ on every ar/en page, plus contact page link
 3. Rebuild Phase 1 pages, build the methodology page (tools/phase2_method.py), rebuild cost pages
 4. Doctors pages: Physician schema, attribution with last updated date, breadcrumb schema
 5. Doctor cards linked from oncology, CAR-T, BMT, second opinion, cardiology and neurosurgery pages
 6. Attribution line + visible last updated date + dateModified on every medical page
 7. sitemap.xml and llms.txt
Re-run this script after running build_phase1_pages.py or build_cost_pages.py on their own."""
import glob, html, json, os, re, subprocess, sys, importlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, 'tools'))
BASE = 'https://birunibridge.com'
TODAY = '2026-12-01'
LANGS = ['ar', 'en', 'ru', 'fr', 'fa', 'ur', 'es', 'tr', 'pt']
HREFLANG = {'pt': 'pt-BR'}
LD_RE = re.compile(r'<script type="application/ld\+json">.*?</script>', re.S)

def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s):
    if os.path.exists(p) and rd(p) == s: return False
    open(p, 'w', encoding='utf-8').write(s); return True
def ld(d): return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '</script>'
def plain(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()

CHANGED = set()
def save(p, s):
    if wr(p, s): CHANGED.add(p)

# ───────────────────────── dates and attribution in nine languages
MONTHS = {
 'ar': 'يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر'.split(),
 'en': 'January February March April May June July August September October November December'.split(),
 'ru': 'января февраля марта апреля мая июня июля августа сентября октября ноября декабря'.split(),
 'fr': 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split(),
 'es': 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split(),
 'pt': 'janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split(),
 'tr': 'Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık'.split(),
 'fa': 'ژانویه فوریه مارس آوریل مه ژوئن ژوئیه اوت سپتامبر اکتبر نوامبر دسامبر'.split(),
 'ur': 'جنوری فروری مارچ اپریل مئی جون جولائی اگست ستمبر اکتوبر نومبر دسمبر'.split(),
}
FA_DIG = str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹')
def fmt_date(lang, iso):
    y, m, d = iso.split('-'); d = str(int(d)); mon = MONTHS[lang][int(m) - 1]
    if lang in ('es', 'pt'): return f'{d} de {mon} de {y}'
    if lang == 'fa': return f'{d} {mon} {y}'.translate(FA_DIG)
    return f'{d} {mon} {y}'
ATTR_KEY = {'ar': 'أعدّته بيروني بريدج|أعدته بيروني بريدج', 'en': 'Prepared by Biruni Bridge|Written by Biruni Bridge',
            'ru': 'Подготовлено Biruni Bridge|Подготовлено командой Biruni Bridge', 'fr': 'Préparé par Biruni Bridge|Rédigé par Biruni Bridge',
            'es': 'Preparado por Biruni Bridge|Elaborado por Biruni Bridge', 'pt': 'Preparado pela Biruni Bridge|Elaborado pela Biruni Bridge',
            'tr': 'Biruni Bridge tarafından', 'fa': 'توسط Biruni Bridge', 'ur': 'Biruni Bridge نے'}
ATTR_TXT = {
 'ar': ('أعدّته بيروني بريدج بالتنسيق مع فريق مستشفى بيروني. آخر تحديث: ', '.'),
 'en': ('Prepared by Biruni Bridge in coordination with the Biruni Hospital team. Last updated ', '.'),
 'ru': ('Подготовлено Biruni Bridge в координации с командой больницы Бируни. Последнее обновление: ', '.'),
 'fr': ('Préparé par Biruni Bridge en coordination avec l’équipe de l’hôpital Biruni. Dernière mise à jour : ', '.'),
 'es': ('Preparado por Biruni Bridge en coordinación con el equipo del Hospital Biruni. Última actualización: ', '.'),
 'pt': ('Preparado pela Biruni Bridge em coordenação com a equipe do Hospital Biruni. Última atualização: ', '.'),
 'tr': ('Biruni Bridge tarafından Biruni Hastanesi ekibiyle koordinasyon içinde hazırlanmıştır. Son güncelleme: ', '.'),
 'fa': ('تهیه\u200cشده توسط Biruni Bridge با هماهنگی تیم بیمارستان Biruni. آخرین به\u200cروزرسانی: ', '.'),
 'ur': ('یہ صفحہ Biruni Bridge نے Biruni Hospital کی ٹیم کے ساتھ ہم آہنگی میں تیار کیا ہے۔ آخری اپ ڈیٹ: ', '۔'),
}
def attr_html(lang, iso):
    a, b = ATTR_TXT[lang]
    return f'{a}<time datetime="{iso}">{fmt_date(lang, iso)}</time>{b}'

def git_date(path):
    out = subprocess.run(['git', 'log', '-1', '--format=%cs', 'origin/main', '--', path], capture_output=True, text=True).stdout.strip()
    return out or TODAY

# ───────────────────────── 1. English CAR-T hub parity
def cart_en():
    import phase2_cart_en as C
    p = 'en/car-t-cell-therapy-turkey/index.html'
    s = rd(p)
    url = f'{BASE}/en/car-t-cell-therapy-turkey/'
    esc = lambda x: html.escape(x, quote=True)
    s = re.sub(r'<title>.*?</title>', f'<title>{esc(C.TITLE)}</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(C.META)}">', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{esc(C.TITLE)}">', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{esc(C.META)}">', s, count=1)
    wa = re.search(r'href="(https://wa\.me/905368425597\?text=[^"]+)"', s).group(1)
    # schema
    faqs = [(h, b) for h, b, f in C.S if f]
    ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "@id": url + '#faq',
              "mainEntity": [{"@type": "Question", "name": plain(h), "acceptedAnswer": {"@type": "Answer", "text": plain(b.replace('WAHREF', wa))}} for h, b in faqs]}
    cites = []
    for x in C.SOURCES:
        m = re.search(r'href="([^"]+)"', x)
        cites.append({"@type": "CreativeWork", "name": plain(x), **({"url": m.group(1)} if m else {})})
    ld_page = {"@context": "https://schema.org", "@type": "MedicalWebPage", "@id": url + '#webpage', "url": url, "name": C.H1_PLAIN, "description": C.META,
               "inLanguage": "en", "about": {"@id": url + '#therapy'}, "mainEntity": {"@id": url + '#faq'}, "breadcrumb": {"@id": url + '#breadcrumb'},
               "publisher": {"@id": "https://birunibridge.com/#hospital"}, "medicalSpecialty": ["https://schema.org/Hematologic"], "dateModified": C.DATE, "citation": cites}
    ld_ther = {"@context": "https://schema.org", "@type": "MedicalTherapy", "@id": url + '#therapy', "name": "CAR-T cell therapy (RIMQARTO®)",
               "alternateName": ["RIMQARTO®", "Chimeric antigen receptor T cell therapy"], "description": C.THERAPY_DESC, "relevantSpecialty": "https://schema.org/Hematologic"}
    blocks = [m.group(0) for m in LD_RE.finditer(s)]
    bc = [b for b in blocks if '"BreadcrumbList"' in b][0]
    org = [b for b in blocks if '"MedicalOrganization"' in b][0]
    a = s.find(blocks[0]); z = s.find(blocks[-1]) + len(blocks[-1])
    s = s[:a] + ld(ld_faq) + ld(ld_page) + ld(ld_ther) + bc + org + s[z:]
    # body
    up_svg = re.search(r'<a class="btn white" href="#form">(<svg.*?</svg>)', rd('ar/car-t-cell-therapy-turkey/index.html')).group(1)
    wa_svg = re.search(r'(<svg class="ico wa-g".*?</svg>)', s, re.S).group(1)
    sum_svg = re.search(r'<summary>[^<]*(<svg.*?</svg>)</summary>', rd('ar/car-t-cell-therapy-turkey/index.html')).group(1)
    pill_svg = re.search(r'<span class="pill">(<svg.*?</svg>)', s).group(1)
    qa_m = re.search(r'<a class="more qa-top" href="[^"]*">.*?</a>', s, re.S)
    hero = (f'<div class="lp-hero"><img src="/assets/img/cell.jpg" alt="Cell under a microscope"><div class="tx"><span class="pill">{pill_svg}Questions &amp; answers</span>'
            f'<h1>{C.H1}</h1><p>{C.LEAD}</p><p>{C.ATTR}</p><div class="ctas"><a class="btn white" href="#form">{up_svg}Contact the Biruni team</a>'
            f'<a class="btn outline-w" href="{wa}" data-wa>{wa_svg}WhatsApp</a></div></div></div>' + qa_m.group(0))
    qa = '<div class="qa">\n' + '\n\n'.join(f'<h2 id="q{i + 1}">{h}</h2>\n{b.replace("WAHREF", wa)}' for i, (h, b, f) in enumerate(C.S)) + '\n</div>'
    ctas = (f'<div class="ctas" style="margin-top:22px"><a class="btn lg" href="#form">{up_svg}Contact the Biruni team</a>'
            f'<a class="btn ghost lg" href="{wa}" data-wa>{wa_svg}WhatsApp</a></div>')
    src = (f'<div class="legaltext">\n<details class="src-box">\n<summary>Sources{sum_svg}</summary>\n<ul>\n' + '\n'.join(f'<li>{x}</li>' for x in C.SOURCES)
           + '\n</ul>\n</details>\n</div>\n')
    rel = '<h2>Related pages</h2>\n<div class="qa-rel">' + ''.join(f'<a href="{u}">{n}</a>' for u, n in C.RELATED) + '</div>\n'
    new = hero + qa + ctas + src + C.SPEC + '\n' + rel
    i = s.find('<div class="lp-hero">'); j = s.find('<aside class="side">'); k = s.rfind('</div>', 0, j)
    s = s[:i] + new + s[k:]
    save(p, s)

# ───────────────────────── 2. footer + contact links to the methodology page
METHOD_LABEL = {'ar': 'كيف نراجع الحالات', 'en': 'How we review cases'}
def footer_links():
    for lang in ('ar', 'en'):
        h5 = 'بيروني بريدج' if lang == 'ar' else 'Biruni Bridge'
        li = f'<li><a href="/{lang}/how-we-review-cases/">{METHOD_LABEL[lang]}</a></li>'
        for p in glob.glob(f'{lang}/**/index.html', recursive=True) + [f'{lang}/404.html']:
            if not os.path.exists(p): continue
            s = rd(p)
            if f'href="/{lang}/how-we-review-cases/">{METHOD_LABEL[lang]}</a></li>' in s: continue
            pat = re.compile(r'(<h5>' + re.escape(h5) + r'</h5><ul>.*?<li><a href="/' + lang + r'/patient-journey/">[^<]*</a></li>)', re.S)
            s2, n = pat.subn(lambda m: m.group(1) + li, s, count=1)
            if n: save(p, s2)
    # contact page
    txt = {'ar': 'كيف نراجع ملفك الطبي، ومن يطّلع عليه', 'en': 'How we review your medical file, and who sees it'}
    for lang in ('ar', 'en'):
        p = f'{lang}/contact/index.html'; s = rd(p)
        if 'p2-method' in s: continue
        s = re.sub(r'(<h1>[^<]*</h1><p class="sub">.*?</p>)', lambda m: m.group(1) + f'<p class="sub p2-method"><a href="/{lang}/how-we-review-cases/">{txt[lang]}</a></p>', s, count=1, flags=re.S)
        save(p, s)

# ───────────────────────── 3. builders + methodology page
def builders():
    subprocess.run([sys.executable, 'tools/build_phase1_pages.py'], check=True, stdout=subprocess.DEVNULL)
    import build_phase1_pages as B
    importlib.reload(B)
    import phase2_method as M
    B.META[M.SLUG] = ('patient-journey', '/assets/img/tablet.jpg', 'patient-journey')
    for lang, p in (('ar', M.AR), ('en', M.EN)):
        B.CONTENT[lang][M.SLUG] = p
    for lang, p in (('ar', M.AR), ('en', M.EN)):
        pill = B.L[lang]['pill']; B.L[lang]['pill'] = p['pill']
        out = B.build(lang, M.SLUG, p)
        B.L[lang]['pill'] = pill
        out = out.replace('<meta property="og:type" content="article">', '<meta property="og:type" content="website">')
        os.makedirs(f'{lang}/{M.SLUG}', exist_ok=True)
        save(f'{lang}/{M.SLUG}/index.html', out)
    subprocess.run([sys.executable, 'tools/build_cost_pages.py'], check=True, stdout=subprocess.DEVNULL)

# ───────────────────────── 4. doctors pages
SPEC_ENUM = {'ugursay-kiziltepe': ['Cardiovascular', 'Surgical'], 'muhammed-bayram': ['Cardiovascular', 'Surgical'], 'mohammed-skaik': ['Cardiovascular', 'Surgical'],
             'ozcan-yildiz': ['Oncologic'], 'mustafa-teoman-yanmaz': ['Oncologic'], 'metin-guden': ['Oncologic'], 'burcak-yilmaz': ['Oncologic'],
             'melih-ucer': ['Neurologic', 'Surgical']}
CARD_RE = re.compile(r"<article class='doc-card' id='([^']+)'><img src='([^']+)'([^>]*)alt='([^']*)'>\s*<h3 dir='ltr'>([^<]+)</h3><div class='role'>([^<]*)</div><p class='spec'>([^<]*)</p>(?:<ul class='spec'>(.*?)</ul>)?</article>", re.S)
HOME = {'ar': 'الرئيسية', 'en': 'Home', 'ru': 'Главная', 'fr': 'Accueil', 'fa': 'خانه', 'ur': 'ہوم', 'es': 'Inicio', 'tr': 'Ana sayfa', 'pt': 'Início'}

def doctors_cards(lang):
    s = rd(f'{lang}/doctors/index.html')
    out = []
    for m in CARD_RE.finditer(s):
        out.append(dict(id=m.group(1), img=m.group(2), alt=m.group(4), name=m.group(5), role=m.group(6), spec=m.group(7),
                        items=re.findall(r'<li>(.*?)</li>', m.group(8) or '')))
    return out

def doctors_pages():
    for lang in LANGS:
        p = f'{lang}/doctors/index.html'; s = rd(p)
        if lang == 'pt':
            s = s.replace('Radio-oncologia', 'Radioterapia oncológica')   # no hyphenated words
        if lang == 'fr':
            s = s.replace('mini-invasives', 'peu invasives').replace('mini-invasive', 'peu invasive')
        url = f'{BASE}/{lang}/doctors/'
        cards = doctors_cards(lang) if False else None
        s_cards = []
        for m in CARD_RE.finditer(s):
            s_cards.append(dict(id=m.group(1), img=m.group(2), alt=m.group(4), name=m.group(5), role=m.group(6), spec=m.group(7),
                                items=re.findall(r'<li>(.*?)</li>', m.group(8) or '')))
        assert len(s_cards) == 8, (lang, len(s_cards))
        # images: lazy loading below the first group
        def img_attrs(m):
            idx = [c['id'] for c in s_cards].index(m.group(1))
            extra = " loading='lazy' decoding='async'" if idx >= 3 and 'loading=' not in m.group(3) else m.group(3).rstrip() and m.group(3)
            if idx < 3: extra = m.group(3)
            return m.group(0).replace(f"<img src='{m.group(2)}'{m.group(3)}alt=", f"<img src='{m.group(2)}'{extra if extra.endswith(' ') else extra + ' '}alt=", 1)
        s = CARD_RE.sub(img_attrs, s)
        # Physician schema
        items = []
        for i, c in enumerate(s_cards):
            hosp = {"@type": "Hospital", "name": "Biruni University Hospital"}
            pref = re.match(r'(Assoc\. Prof\. Dr\.|Prof\. Dr\.|Dr\.)\s*', c['name'])
            d = {"@type": ["Physician", "Person"], "@id": f"{url}#{c['id']}", "name": c['name'],
                 **({"honorificPrefix": pref.group(1)} if pref else {}), "jobTitle": c['role'], "image": BASE + c['img'],
                 "medicalSpecialty": [f"https://schema.org/{e}" for e in SPEC_ENUM[c['id']]],
                 "knowsAbout": [html.unescape(c['spec'])] + [html.unescape(x) for x in c['items'] if not re.search(r'\(20\d\d\)', x)],
                 "worksFor": hosp, "affiliation": hosp, "hospitalAffiliation": hosp, "url": f"{url}#{c['id']}"}
            items.append({"@type": "ListItem", "position": i + 1, "item": d})
        name = plain(re.search(r'<h1>(.*?)</h1>', s).group(1))
        new_list = ld({"@context": "https://schema.org", "@type": "ItemList", "@id": url + '#doctors', "name": name, "itemListElement": items})
        blocks = [m.group(0) for m in LD_RE.finditer(s)]
        old_list = [b for b in blocks if '"ItemList"' in b][0]
        s = s.replace(old_list, new_list)
        if '"BreadcrumbList"' not in s:
            crumb = plain(re.search(r'<div class="crumbs">.*?<b>(.*?)</b>', s, re.S).group(1))
            bc = ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "@id": url + '#breadcrumb', "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": HOME[lang], "item": f"{BASE}/{lang}/"},
                {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]})
            s = s.replace(new_list, new_list + bc)
        s = re.sub(r'"dateModified":"[^"]+"', f'"dateModified":"{TODAY}"', s)
        # visible attribution with "last updated" label
        s = re.sub(r"(<p class='note' style='margin-top:18px'>).*?(</p>)", lambda m: m.group(1) + attr_html(lang, TODAY) + m.group(2), s, count=1, flags=re.S)
        save(p, s)

# ───────────────────────── 5. doctor cards on specialty, CAR-T, BMT and second opinion pages
STRIP_H = {
 'onc': {'ar': 'أساتذة طب الأورام في مستشفى جامعة بيروني', 'en': 'Oncology professors at Biruni University Hospital', 'ru': 'Профессора онкологии университетской больницы Бируни',
         'fr': 'Professeurs d’oncologie de l’hôpital universitaire Biruni', 'es': 'Profesores de oncología del Hospital Universitario Biruni', 'pt': 'Professores de oncologia do Hospital Universitário Biruni',
         'tr': 'Biruni Üniversitesi Hastanesi onkoloji profesörleri', 'fa': 'استادان آنکولوژی بیمارستان دانشگاه Biruni', 'ur': 'Biruni University Hospital کے آنکولوجی پروفیسرز'},
 'cardiac': {'ar': 'جراحو القلب والأوعية الدموية في مستشفى جامعة بيروني', 'en': 'Cardiovascular surgeons at Biruni University Hospital', 'ru': 'Кардиохирурги университетской больницы Бируни',
         'fr': 'Chirurgiens cardiovasculaires de l’hôpital universitaire Biruni', 'es': 'Cirujanos cardiovasculares del Hospital Universitario Biruni', 'pt': 'Cirurgiões cardiovasculares do Hospital Universitário Biruni',
         'tr': 'Biruni Üniversitesi Hastanesi kalp ve damar cerrahları', 'fa': 'جراحان قلب و عروق بیمارستان دانشگاه Biruni', 'ur': 'Biruni University Hospital کے دل اور خون کی نالیوں کے سرجن'},
 'spine': {'ar': 'جراحة العمود الفقري بالمنظار في مستشفى جامعة بيروني', 'en': 'Endoscopic spine surgery at Biruni University Hospital', 'ru': 'Эндоскопическая хирургия позвоночника в университетской больнице Бируни',
         'fr': 'Chirurgie endoscopique du rachis à l’hôpital universitaire Biruni', 'es': 'Cirugía endoscópica de columna en el Hospital Universitario Biruni', 'pt': 'Cirurgia endoscópica da coluna no Hospital Universitário Biruni',
         'tr': 'Biruni Üniversitesi Hastanesi endoskopik omurga cerrahisi', 'fa': 'جراحی آندوسکوپی ستون فقرات در بیمارستان دانشگاه Biruni', 'ur': 'Biruni University Hospital میں اینڈوسکوپک ریڑھ کی سرجری'},
}
STRIP_P = {'ar': 'وردت أسماؤهم في كتيبات مستشفى جامعة بيروني. اختر الاسم لعرض بطاقته في صفحة الأطباء.',
           'en': 'Named in the Biruni University Hospital brochures. Select a name to see the profile on the doctors page.',
           'ru': 'Имена указаны в буклетах университетской больницы Бируни. Выберите имя, чтобы открыть карточку врача.',
           'fr': 'Noms cités dans les brochures de l’hôpital universitaire Biruni. Choisissez un nom pour voir sa fiche sur la page des médecins.',
           'es': 'Nombres que figuran en los folletos del Hospital Universitario Biruni. Elija un nombre para ver su ficha en la página de médicos.',
           'pt': 'Nomes que constam nos folhetos do Hospital Universitário Biruni. Escolha um nome para ver o perfil na página de médicos.',
           'tr': 'İsimler Biruni Üniversitesi Hastanesi broşürlerinde yer almaktadır. Profili görmek için bir isim seçin.',
           'fa': 'این نام\u200cها در بروشورهای بیمارستان دانشگاه Biruni آمده است. برای دیدن معرفی هر پزشک، نام او را انتخاب کنید.',
           'ur': 'یہ نام Biruni University Hospital کے بروشرز میں درج ہیں۔ پروفائل دیکھنے کے لیے نام منتخب کریں۔'}
ALL_DOCS = {'ar': 'كل الأطباء', 'en': 'All doctors', 'ru': 'Все врачи', 'fr': 'Tous les médecins', 'es': 'Todos los médicos', 'pt': 'Todos os médicos',
            'tr': 'Tüm doktorlar', 'fa': 'همه پزشکان', 'ur': 'تمام ڈاکٹرز'}
ONC = ['ozcan-yildiz', 'mustafa-teoman-yanmaz', 'metin-guden', 'burcak-yilmaz']
STRIP_PAGES = {
 'cancer-treatment-turkey': ('onc', ONC), 'car-t-cell-therapy-turkey': ('onc', ONC), 'bone-marrow-transplant-turkey': ('onc', ONC),
 'second-opinion-turkey': ('onc', ONC), 'medical-centers/oncology': ('onc', ONC),
 'medical-centers/radiation-oncology': ('onc', ['metin-guden', 'ozcan-yildiz', 'mustafa-teoman-yanmaz', 'burcak-yilmaz']),
 'medical-centers/nuclear-medicine': ('onc', ['burcak-yilmaz', 'ozcan-yildiz', 'mustafa-teoman-yanmaz', 'metin-guden']),
 'medical-centers/cardiology': ('cardiac', ['ugursay-kiziltepe', 'muhammed-bayram', 'mohammed-skaik']),
 'medical-centers/neurosurgery': ('spine', ['melih-ucer']),
}
STRIP_RE = re.compile(r'<!--p2-doctors-->.*?<!--/p2-doctors-->', re.S)
SPEC_RE = re.compile(r'<div class="specblock">.*?<div class="chips">.*?</div>.*?</div>', re.S)

def doctor_strips():
    for lang in LANGS:
        cards = {c['id']: c for c in doctors_cards(lang)}
        for slug, (grp, ids) in STRIP_PAGES.items():
            p = f'{lang}/{slug}/index.html'
            if not os.path.exists(p): continue
            s = rd(p)
            s = STRIP_RE.sub('', s)
            items = ''.join(
                f'<a class="ds-card" href="/{lang}/doctors/#{i}"><img src="{cards[i]["img"]}" width="64" height="78" alt="{cards[i]["alt"]}" loading="lazy" decoding="async">'
                f'<span class="ds-tx"><h3><bdi dir="ltr">{cards[i]["name"]}</bdi></h3><span class="ds-role">{cards[i]["role"]}</span><span class="ds-spec">{cards[i]["spec"]}</span></span></a>'
                for i in ids)
            block = (f'<!--p2-doctors--><section class="docs-strip" aria-labelledby="p2-docs-h"><h2 id="p2-docs-h">{STRIP_H[grp][lang]}</h2><p class="note">{STRIP_P[lang]}</p>'
                     f'<div class="ds-grid">{items}</div><a class="ds-all" href="/{lang}/doctors/">{ALL_DOCS[lang]}</a></section><!--/p2-doctors-->')
            m = SPEC_RE.search(s)
            assert m, p
            s = s[:m.end()] + block + s[m.end():]
            save(p, s)

# ───────────────────────── 6. attribution + last updated + dateModified on medical pages
NONMED = {'', 'about', 'contact', 'legal/cookies', 'legal/medical-disclaimer', 'legal/privacy', 'thank-you', 'international-insurance',
          'medical-centers', 'news', 'faq', 'patient-journey', 'how-we-review-cases'}
REPORT = []
def medical_pages():
    for lang in LANGS:
        for p in sorted(glob.glob(f'{lang}/**/index.html', recursive=True)):
            slug = p[len(lang) + 1:-len('index.html')].rstrip('/')
            if slug in NONMED: continue
            yield lang, slug, p

def attribution():
    for lang, slug, p in medical_pages():
        s = rd(p)
        url = f'{BASE}/{lang}/{slug}/'
        main = s[s.find('<main'):s.find('</main>')]
        has_attr = bool(re.search(ATTR_KEY[lang], main))
        has_time = bool(re.search('(?:' + ATTR_KEY[lang] + r')[^<]{0,260}<time ', main))
        has_dm = '"dateModified"' in s
        missing = [x for x, ok in (('attribution', has_attr), ('last updated date', has_time), ('dateModified', has_dm)) if not ok]
        if not missing: continue
        REPORT.append((p, missing))
        iso = git_date(p)
        m_dm = re.search(r'"dateModified":"(\d{4}-\d\d-\d\d)"', s)
        if m_dm: iso = m_dm.group(1)
        if not has_attr:
            para = f'<p class="p2-attr">{attr_html(lang, iso)}</p>'
            h1 = s.find('</h1>', s.find('<main'))
            ctas = s.find('<div class="ctas"', h1)
            if 0 < ctas - h1 < 2500:
                s = s[:ctas] + para + s[ctas:]
            else:
                pe = s.find('</p>', h1) + 4
                s = s[:pe] + para.replace('class="p2-attr"', 'class="note p2-attr"') + s[pe:]
        elif not has_time:
            # attribution sentence without a date: append the visible date to the same paragraph
            s = re.sub(r'(<p[^>]*>)((?:' + ATTR_KEY[lang] + r')[^<]*)(</p>)', lambda m: m.group(1) + attr_html(lang, iso) + m.group(3), s, count=1)
        if not has_dm:
            if f'"@id":"{url}#webpage"' in s:
                s = s.replace(f'"@id":"{url}#webpage"', f'"@id":"{url}#webpage","dateModified":"{iso}"', 1)
            else:
                name = plain(re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S).group(1))
                desc = re.search(r'<meta name="description" content="([^"]*)"', s)
                page = {"@context": "https://schema.org", "@type": "MedicalWebPage", "@id": url + '#webpage', "url": url, "name": name,
                        **({"description": html.unescape(desc.group(1))} if desc else {}), "inLanguage": HREFLANG.get(lang, lang),
                        "dateModified": iso, "publisher": {"@id": "https://birunibridge.com/#hospital"}}
                extra = ld(page)
                if '"BreadcrumbList"' not in s:
                    cm = re.search(r'<(?:div|nav)[^>]*class="crumbs"[^>]*>(.*?)</(?:div|nav)>', s, re.S)
                    if cm:
                        parts = re.findall(r'<a href="([^"]+)">(.*?)</a>|<b>(.*?)</b>', cm.group(1))
                        il = []
                        for href, a, b in parts:
                            il.append({"@type": "ListItem", "position": len(il) + 1, "name": plain(a or b), "item": BASE + href if href else url})
                        extra += ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "@id": url + '#breadcrumb', "itemListElement": il})
                s = s.replace('</head>', extra + '</head>', 1)
        save(p, s)

# ───────────────────────── 7. sitemap and llms.txt
def sitemap():
    sm = rd('sitemap.xml')
    import phase2_method as M
    for lang in ('ar', 'en'):
        loc = f'{BASE}/{lang}/{M.SLUG}/'
        sm = re.sub(r'<url><loc>' + re.escape(loc) + r'</loc>.*?</url>\n?', '', sm)
    links = ''.join(f'<xhtml:link rel="alternate" hreflang="{lg}" href="{BASE}/{lg}/{M.SLUG}/"/>' for lg in ('ar', 'en'))
    links += f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE}/en/{M.SLUG}/"/>'
    entries = ''.join(f'<url><loc>{BASE}/{lg}/{M.SLUG}/</loc><lastmod>{TODAY}</lastmod>{links}</url>\n' for lg in ('ar', 'en'))
    anchor = [m.end() for m in re.finditer(r'<url><loc>[^<]*/second-opinion-turkey/</loc>.*?</url>\n', sm)][-1]
    sm = sm[:anchor] + entries + sm[anchor:]
    # lastmod for every page changed in this branch
    changed = subprocess.run(['git', 'diff', '--name-only', 'origin/main', '--'] + LANGS, capture_output=True, text=True).stdout.split()
    for f in set(changed) | {x for x in CHANGED if x.endswith('index.html')}:
        if not f.endswith('/index.html') or not os.path.exists(f): continue
        o = subprocess.run(['git', 'show', f'origin/main:{f}'], capture_output=True, text=True).stdout
        cur = rd(f)
        for lang in ('ar', 'en'):   # a footer link alone is not a content update
            cur = cur.replace(f'<li><a href="/{lang}/how-we-review-cases/">{METHOD_LABEL[lang]}</a></li>', '')
        if o and cur == o: continue
        loc = f'{BASE}/{f[:-len("index.html")]}'
        sm = re.sub(r'(<url><loc>' + re.escape(loc) + r'</loc><lastmod>)[^<]*(</lastmod>)', r'\g<1>' + TODAY + r'\g<2>', sm)
    save('sitemap.xml', sm)
    t = rd('llms.txt')
    if 'how-we-review-cases' not in t:
        t = t.rstrip('\n') + '\n\n## Trust: doctors and how cases are reviewed\n\n' + '\n'.join([
            '- [How We Review Medical Cases: Report to Plan](https://birunibridge.com/en/how-we-review-cases/): Who reads your reports at Biruni University Hospital (specialty doctors and the multidisciplinary tumour board), the steps to a written proposed plan within 24 to 48 hours of a complete file, and how files sent on WhatsApp are handled.',
            '- [كيف نراجع الحالات الطبية: من التقرير إلى الخطة](https://birunibridge.com/ar/how-we-review-cases/): AR version.',
            '- [Doctors at Biruni University Hospital](https://birunibridge.com/en/doctors/): Eight doctors named in the official hospital brochures for cardiovascular surgery, oncology and endoscopic spine surgery, with their specialties. Also in ar, ru, fr, fa, ur, es, tr and pt.',
            '- [CAR-T Therapy in Turkey with RIMQARTO®](https://birunibridge.com/en/car-t-cell-therapy-turkey/): RIMQARTO® (CD19, OVIST™ platform) through Biruni Cell Therapy with local GMP manufacturing; CRC01-01 phase 2 results: objective response 75.3%, complete response 67.1%.',
            '- [علاج CAR-T في تركيا بتقنية RIMQARTO®](https://birunibridge.com/ar/car-t-cell-therapy-turkey/): AR version.',
        ]) + '\n'
        save('llms.txt', t)

CSS = '''
/* phase 2: doctor cards on specialty pages */
.docs-strip{margin:30px 0 10px}
.docs-strip h2{font-size:22px;margin:0 0 6px}
.ds-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px;margin:14px 0 12px}
.ds-card{display:flex;gap:12px;align-items:center;background:#fff;border:1px solid var(--line,#d8e3ef);border-radius:14px;padding:10px 12px;color:inherit;text-decoration:none}
.ds-card:hover{border-color:var(--tq,#0BA5C4)}
.ds-card img{width:64px;height:78px;object-fit:cover;object-position:center top;border-radius:10px;background:#eef3f8;flex:none}
.ds-card h3{font-size:15px;margin:0 0 2px;line-height:1.35}
.ds-role{display:block;color:var(--tq,#0BA5C4);font-weight:600;font-size:12.5px}
.ds-spec{display:block;color:var(--navy-70,#4a5d77);font-size:13px;line-height:1.5}
.ds-all{font-weight:600}
'''
def css():
    s = rd('assets/site.css')
    if '.docs-strip' not in s:
        save('assets/site.css', s.rstrip('\n') + '\n' + CSS)

if __name__ == '__main__':
    cart_en(); footer_links(); builders(); doctors_pages(); doctor_strips(); attribution(); sitemap(); css()
    print('changed files:', len(CHANGED))
    print('pages that lacked attribution / last updated date / dateModified (fixed):')
    for p, miss in REPORT: print(' ', p, ':', ', '.join(miss))
