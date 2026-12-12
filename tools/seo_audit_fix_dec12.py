#!/usr/bin/env python3
"""Fixes for the Ahrefs site audit of 2026-12-12. Idempotent. Run from anywhere.
1. hreflang: drop es-ES / es-419 alternates (they repeated the /es/ URL under three codes).
2. JSON-LD: Organization availableLanguage -> knowsLanguage; MedicalWebPage medicalSpecialty -> specialty.
3. Article JSON-LD on article pages (og:type article or article:published_time) that lack it.
4. Service JSON-LD (no prices) on the check-up package pages.
"""
import glob, json, os, re, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://birunibridge.com"
ORG = SITE + "/#hospital"
os.chdir(ROOT)
ES_ALT = re.compile(r'<link rel="alternate" hreflang="es-(?:ES|419)" href="[^"]*">')
ES_XALT = re.compile(r'<xhtml:link rel="alternate" hreflang="es-(?:ES|419)" href="[^"]*"/>')
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
ART_TYPES = {"Article", "BlogPosting", "NewsArticle", "MedicalScholarlyArticle", "Report"}
ORG_TYPES = {"Organization", "MedicalOrganization", "Hospital", "MedicalClinic", "LocalBusiness"}
stats = {"hreflang_files": 0, "jsonld_files": 0, "article_added": 0, "service_added": 0}

def meta(head, key, attr="property"):
    for tag in re.findall(r"<meta\b[^>]*>", head):
        a = dict(re.findall(r'([\w:-]+)="([^"]*)"', tag))
        if a.get(attr) == key: return html.unescape(a.get("content", ""))
    return None

def fix_node(n):
    changed = False
    if isinstance(n, dict):
        t = n.get("@type"); ts = set(t if isinstance(t, list) else [t])
        if ts & ORG_TYPES and "availableLanguage" in n:
            n["knowsLanguage"] = n.pop("availableLanguage"); changed = True
        if "MedicalWebPage" in ts and "medicalSpecialty" in n:
            n["specialty"] = n.pop("medicalSpecialty"); changed = True
        if "IndividualPhysician" in ts and "Person" not in ts and "jobTitle" in n:
            n["@type"] = (t if isinstance(t, list) else [t]) + ["Person"]; changed = True
        if "Service" in ts and "inLanguage" in n:
            n.pop("inLanguage"); changed = True
        for v in n.values(): changed |= fix_node(v)
    elif isinstance(n, list):
        for v in n: changed |= fix_node(v)
    return changed

def types_in(data, acc):
    if isinstance(data, dict):
        t = data.get("@type")
        for x in (t if isinstance(t, list) else [t]):
            if x: acc.add(x)
        for v in data.values(): types_in(v, acc)
    elif isinstance(data, list):
        for v in data: types_in(v, acc)
    return acc

def find_type(blocks, ty):
    for d in blocks:
        if isinstance(d, dict):
            t = d.get("@type"); ts = t if isinstance(t, list) else [t]
            if ty in ts: return d
    return None

def dump(d): return json.dumps(d, ensure_ascii=False, separators=(",", ":"))

for p in glob.glob("**/*.html", recursive=True):
    if p.startswith(("unavailable/", "tools/", "node_modules/")): continue
    s = open(p, encoding="utf-8").read(); orig = s
    t = ES_ALT.sub("", s)
    if t != s: stats["hreflang_files"] += 1; s = t
    blocks = []; ld_changed = False
    def rep(m):
        global ld_changed
        try: d = json.loads(m.group(2))
        except Exception: return m.group(0)
        blocks.append(d)
        if fix_node(d):
            globals()["ld_changed"] = True
            return m.group(1) + dump(d) + m.group(3)
        return m.group(0)
    globals()["ld_changed"] = False
    s = LD.sub(rep, s)
    if globals()["ld_changed"]: stats["jsonld_files"] += 1
    head = s.split("</head>")[0]
    url = "/" + (p[:-10] if p.endswith("index.html") else p)
    noindex = bool(re.search(r'<meta[^>]+name="robots"[^>]+noindex', head))
    alltypes = set()
    for d in blocks: types_in(d, alltypes)
    is_article = meta(head, "og:type") == "article" or meta(head, "article:published_time")
    lang = (re.search(r'<html[^>]*\slang="([^"]+)"', s) or [None, "en"])[1]
    if is_article and not noindex and not (alltypes & ART_TYPES) and "/thank-you/" not in url:
        wp = find_type(blocks, "MedicalWebPage") or find_type(blocks, "WebPage") or {}
        title = meta(head, "og:title") or (re.search(r"<title>(.*?)</title>", head, re.S) or [None, ""])[1]
        title = html.unescape(re.sub(r"<[^>]+>", "", title)).strip()
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
        headline = html.unescape(re.sub(r"<[^>]+>", "", h1.group(1))).strip() if h1 else title
        if len(headline) > 110: headline = title[:110]
        desc = meta(head, "og:description") or meta(head, "description", "name") or wp.get("description")
        pub = meta(head, "article:published_time") or wp.get("datePublished") or wp.get("dateModified")
        mod = meta(head, "article:modified_time") or wp.get("dateModified") or pub
        img = meta(head, "og:image") or SITE + "/assets/img/facade_hero.jpg"
        art = {"@context": "https://schema.org", "@type": "Article", "@id": SITE + url + "#article",
               "headline": headline, "description": desc, "inLanguage": lang,
               "mainEntityOfPage": {"@id": SITE + url + "#webpage"} if wp else SITE + url,
               "url": SITE + url, "image": [img],
               "author": {"@type": "Organization", "name": "Biruni Bridge", "url": SITE + "/"},
               "publisher": {"@id": ORG}}
        if pub: art["datePublished"] = pub
        if mod: art["dateModified"] = mod
        art = {k: v for k, v in art.items() if v}
        s = s.replace("</head>", '<script type="application/ld+json">' + dump(art) + "</script></head>", 1)
        stats["article_added"] += 1
    if re.match(r"^/[a-z]{2}/check-up/$", url) and '"@type":"Service"' not in s:
        pk = re.findall(r'<div class="pkg[^"]*"><h3>(.*?)</h3>', s)
        wp = find_type(blocks, "MedicalWebPage") or {}
        svc = {"@context": "https://schema.org", "@type": "Service", "@id": SITE + url + "#service",
               "name": wp.get("name") or meta(head, "og:title"), "description": meta(head, "description", "name") or wp.get("description"),
               "serviceType": "Preventive health check-up", "url": SITE + url,
               "provider": {"@id": ORG}, "areaServed": "Worldwide",
               "availableChannel": {"@type": "ServiceChannel", "serviceUrl": SITE + url,
                                    "servicePhone": {"@type": "ContactPoint", "telephone": "+90 536 842 55 97"}}}
        if pk:
            svc["hasOfferCatalog"] = {"@type": "OfferCatalog", "name": svc["name"],
                "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": html.unescape(re.sub(r"<[^>]+>", "", x)).strip()}} for x in pk]}
        svc = {k: v for k, v in svc.items() if v}
        s = s.replace("</head>", '<script type="application/ld+json">' + dump(svc) + "</script></head>", 1)
        stats["service_added"] += 1
    if s != orig: open(p, "w", encoding="utf-8").write(s)

sm = open("sitemap.xml", encoding="utf-8").read()
sm2 = ES_XALT.sub("", sm)
if sm2 != sm: open("sitemap.xml", "w", encoding="utf-8").write(sm2)
stats["sitemap_es_variants_removed"] = len(ES_XALT.findall(sm))
print(stats)
