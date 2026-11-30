#!/usr/bin/env python3
"""Generate Arabic and English cost comparison pages for Biruni Bridge."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((Path(__file__).with_name("cost_pages_data.json")).read_text(encoding="utf-8"))
BASE = "https://birunibridge.com"
TODAY = "2026-11-30"
MODIFIED, MODIFIED_AR, MODIFIED_EN = "2026-12-01", "1 ديسمبر 2026", "1 December 2026"
WIDTHS = [8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 35, 38, 40, 42, 45, 48, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100]
CRUMB_SVG_AR = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="m15 18-6-6 6-6"/></svg>'
CRUMB_SVG_EN = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg>'


def asset_hash(rel: str) -> str:
    data = (ROOT / rel).read_bytes()
    return hashlib.sha256(data).hexdigest()[:8]

def css_href() -> str:
    return f"/assets/cost-comparison.css?v={asset_hash('assets/cost-comparison.css')}"

def js_href() -> str:
    return f"/assets/cost-comparison.js?v={asset_hash('assets/cost-comparison.js')}"

BOOT_SCRIPT = '<script>(function(){try{if(!window.matchMedia("(prefers-reduced-motion: reduce)").matches)document.documentElement.classList.add("pc-anim");}catch(e){}})();</script>\n'

def wa_url(lang: str, topic: str) -> str:
    msg = (
        f"مرحباً (Biruni Bridge) – {topic}: أريد الاستفسار"
        if lang == "ar"
        else f"Hello (Biruni Bridge) – {topic}: I would like to ask about this page"
    )
    return "https://wa.me/905368425597?text=" + quote(msg, safe="")

def snap_width(pct: float) -> int:
    pct = max(8, min(100, pct))
    return min(WIDTHS, key=lambda w: abs(w - pct))

def bar_class(eur, max_eur) -> str:
    if not eur or not max_eur:
        return ""
    return f"pc-w-{snap_width(100 * eur / max_eur)}"

def load_template(lang: str) -> str:
    # chrome (header, footer) from the current live check-up page in the repo
    src = ROOT / lang / "check-up" / "index.html"
    return src.read_text(encoding="utf-8")

def split_chrome(html: str) -> tuple[str, str]:
    i = html.find("<main")
    j = html.find("</main>")
    if i < 0 or j < 0:
        raise SystemExit("template missing main")
    return html[:i], html[j + len("</main>"):]

def rewrite_head(head: str, lang: str, path: str, title: str, desc: str, schema: dict) -> str:
    other = "en" if lang == "ar" else "ar"
    url = f"{BASE}/{lang}/{path}"
    locale = "ar_AR" if lang == "ar" else "en_US"
    head = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", head, count=1, flags=re.S)
    if re.search(r'<meta name="description"', head):
        head = re.sub(
            r'<meta name="description" content="[^"]*"',
            f'<meta name="description" content="{desc}"',
            head,
            count=1,
        )
    else:
        head = head.replace("</title>", f'</title>\n<meta name="description" content="{desc}">', 1)
    if re.search(r'rel="canonical"', head):
        head = re.sub(r'<link rel="canonical" href="[^"]*"', f'<link rel="canonical" href="{url}"', head)
    else:
        head = head.replace("</title>", f'</title>\n<link rel="canonical" href="{url}">', 1)
    # drop existing hreflang and rebuild
    head = re.sub(r'\n?<link rel="alternate" hreflang="[^"]+" href="[^"]+"\s*/?>', "", head)
    alts = (
        f'<link rel="alternate" hreflang="ar" href="{BASE}/ar/{path}">\n'
        f'<link rel="alternate" hreflang="en" href="{BASE}/en/{path}">\n'
        f'<link rel="alternate" hreflang="x-default" href="{BASE}/en/{path}">'
    )
    if 'rel="canonical"' in head:
        head = re.sub(r'(<link rel="canonical" href="[^"]*"\s*/?>)', r"\1\n" + alts, head, count=1)
    else:
        head = head.replace("</head>", alts + "\n</head>", 1)
    for prop, val in {
        "og:title": title,
        "og:description": desc,
        "og:url": url,
        "og:locale": locale,
    }.items():
        if f'property="{prop}"' in head or f"property='{prop}'" in head:
            head = re.sub(
                rf'<meta property="{prop}" content="[^"]*"',
                f'<meta property="{prop}" content="{val}"',
                head,
            )
    head = re.sub(
        r'<script type="application/ld\+json">.*?</script>',
        "",
        head,
        flags=re.S,
    )
    schema_json = json.dumps(schema, ensure_ascii=False, separators=(",", ":"))
    head = head.replace(
        "</head>",
        f'<script type="application/ld+json">{schema_json}</script>\n</head>',
        1,
    )
    href = css_href()
    if "cost-comparison.css?v=" not in head:
        if 'href="/assets/cost-comparison.css"' in head:
            head = head.replace(
                'href="/assets/cost-comparison.css"',
                f'href="{href}"',
            )
        elif '<link rel="stylesheet" href="/assets/site.css">' in head:
            head = head.replace(
                '<link rel="stylesheet" href="/assets/site.css">',
                f'<link rel="stylesheet" href="/assets/site.css">\n<link rel="stylesheet" href="{href}">',
                1,
            )
        else:
            head = head.replace(
                'href="/assets/site.css"',
                f'href="/assets/site.css">\n<link rel="stylesheet" href="{href}"',
                1,
            )
    if "pc-anim" not in head:
        head = head.replace("</head>", BOOT_SCRIPT + "</head>", 1)
    # language switcher: AR and EN only
    def lang_block(m=None):
        ar_on = ' class="on"' if lang == "ar" else ""
        en_on = ' class="on"' if lang == "en" else ""
        return (
            f'<div class="langs">\n'
            f'<a{ar_on} href="/ar/{path}" hreflang="ar" lang="ar">AR</a>\n'
            f'<a{en_on} href="/en/{path}" hreflang="en" lang="en">EN</a>\n'
            f"</div>"
        )
    head = re.sub(
        r'<div class="langs">.*?</div>',
        lang_block,
        head,
        count=1,
        flags=re.S,
    )
    return head

def rewrite_nav(head: str, lang: str, wa: str) -> str:
    cost_href = f"/{lang}/cost-of-treatment/"
    contact = f"/{lang}/contact/"
    cost_label = "أسعار العلاج" if lang == "ar" else "Treatment prices"
    # remove current on from checkup
    head = head.replace('href="/ar/check-up/" class="on"', 'href="/ar/check-up/"')
    head = head.replace('href="/en/check-up/" class="on"', 'href="/en/check-up/"')
    menu = re.search(r'<nav class="menu"[^>]*>.*?</nav>', head, flags=re.S)
    menu_html = menu.group(0) if menu else ""
    if f'href="{cost_href}"' not in menu_html:
        insert = f'<a href="{cost_href}" class="on">{cost_label}</a>\n'
        if lang == "ar":
            head = head.replace(
                '<a href="/ar/patient-journey/">رحلة المريض</a>',
                '<a href="/ar/patient-journey/">رحلة المريض</a>\n' + insert,
                1,
            )
        else:
            # EN checkup uses "Patient journey"
            head = re.sub(
                r'(<a href="/en/patient-journey/">[^<]+</a>)',
                r"\1\n" + insert,
                head,
                count=1,
            )
    # header CTA should go to contact, not #form
    head = re.sub(
        r'(<a class="btn hide-m" href=)"#form"',
        rf'\1"{contact}"',
        head,
        count=1,
    )
    # WhatsApp links in topbar
    head = re.sub(
        r'href="https://wa\.me/905368425597[^"]*"',
        f'href="{wa}"',
        head,
    )
    return head


def crumbs(lang: str, items: list[tuple[str, str, bool]]) -> str:
    svg = CRUMB_SVG_AR if lang == "ar" else CRUMB_SVG_EN
    parts = []
    for href, label, current in items:
        parts.append(f"<b>{label}</b>" if current else f'<a href="{href}">{label}</a>')
    return '<div class="crumbs">' + svg.join(parts) + "</div>"

def hero(lang: str, crumbs_html: str, pill: str, h1: str, lede: str) -> str:
    return (
        '<section class="phero"><div class="wrap">'
        f"{crumbs_html}"
        '<div class="phg"><div>'
        f'<span class="pill">{pill}</span>'
        f"<h1>{h1}</h1>"
        f'<p class="sub">{lede}</p>'
        "</div></div></div></section>"
    )

def comparison(lang: str, rows: list[dict]) -> str:
    if not rows:
        return ""
    usable = [r for r in rows if r.get("eur")]
    max_eur = max((r["eur"] for r in usable), default=0)
    heading = "مقارنة الأسعار المنشورة" if lang == "ar" else "Published price comparison"
    items = []
    for r in rows:
        hl = " pc-row-tr" if r.get("hl") else ""
        code_hl = " pc-code-tr" if r.get("hl") else ""
        name = r["name_ar"] if lang == "ar" else r["name_en"]
        price = r["price_ar"] if lang == "ar" else r["price_en"]
        eq = r["eq_ar"] if lang == "ar" else r["eq_en"]
        scope = r["scope_ar"] if lang == "ar" else r["scope_en"]
        eq_html = f'<span class="pc-equiv">{eq}</span>' if eq else ""
        w = bar_class(r.get("eur"), max_eur)
        bar = f'<span class="pc-bar" aria-hidden="true"><span class="pc-fill {w}"></span></span>' if w else ""
        items.append(
            f'<div class="pc-row{hl}">'
            f'<div class="pc-head"><span class="pc-code{code_hl}">{r["code"]}</span>'
            f'<span class="pc-name">{name}</span>'
            f'<span class="pc-price">{price}{eq_html}</span></div>'
            f"{bar}"
            f'<p class="pc-scope">{scope}</p></div>'
        )
    return f'<h2>{heading}</h2><div class="pc-list">{"".join(items)}</div>'

def packages_table(lang: str, title: str, rows: list[dict]) -> str:
    if not rows:
        return ""
    pkg = "الباقة" if lang == "ar" else "Package"
    price = "السعر" if lang == "ar" else "Price"
    body = []
    for r in rows:
        name = r["ar"] if lang == "ar" else r["en"]
        pr = r["price_ar"] if lang == "ar" else r["price_en"]
        eq = r["eq_ar"] if lang == "ar" else r["eq_en"]
        body.append(
            f"<tr><th>{name}</th><td><span dir=\"ltr\">{pr}</span>"
            f'<div class="pc-equiv">{eq}</div></td></tr>'
        )
    return (
        f"<h2>{title}</h2><div class=\"pc-tablewrap\"><table class=\"pc-table\">"
        f"<thead><tr><th>{pkg}</th><th>{price}</th></tr></thead>"
        f"<tbody>{''.join(body)}</tbody></table></div>"
    )

def sources_box(lang: str, sources: list[dict], include_ecb: bool = True) -> str:
    items = list(sources)
    if include_ecb:
        items.append(DATA["ecb"])
    if not items:
        return ""
    label = "المصادر" if lang == "ar" else "Sources"
    lis = []
    for s in items:
        text = s["ar"] if lang == "ar" else s["en"]
        url = s.get("url")
        if url:
            lis.append(f'<li>{text} <a href="{url}" rel="noopener noreferrer" target="_blank">{url}</a></li>')
        else:
            lis.append(f"<li>{text}</li>")
    return (
        f'<details class="sp-src-box"><summary>{label}</summary>'
        f'<ol>{"".join(lis)}</ol></details>'
    )

def faqs_html(lang: str, faqs: list[dict]) -> str:
    if not faqs:
        return ""
    heading = "الأسئلة الشائعة" if lang == "ar" else "Questions"
    blocks = []
    for f in faqs:
        q = f["q_ar"] if lang == "ar" else f["q_en"]
        a = f["a_ar"] if lang == "ar" else f["a_en"]
        blocks.append(f"<details><summary>{q}</summary><p>{a}</p></details>")
    return f'<section class="faq" id="faq"><h2>{heading}</h2>{"".join(blocks)}</section>'

def cta(lang: str, wa: str) -> str:
    if lang == "ar":
        return (
            '<div class="pc-cta"><h2>تواصل مع فريق بيروني</h2>'
            "<p>نحن في بيروني بريدج، بالتنسيق مع فريق مستشفى بيروني، نراجع ملفك ونضع عرضا مكتوبا يناسب خطتك العلاجية.</p>"
            f'<div class="ctas"><a class="btn" href="{wa}" data-wa>واتساب</a>'
            '<a class="btn ghost" href="/ar/contact/">أرسل تقريرك الطبي</a></div></div>'
        )
    return (
        '<div class="pc-cta"><h2>Contact the Biruni team</h2>'
        "<p>We at Biruni Bridge, in coordination with the Biruni Hospital team, review your file and prepare a written quote that matches your treatment plan.</p>"
        f'<div class="ctas"><a class="btn" href="{wa}" data-wa>WhatsApp</a>'
        '<a class="btn ghost" href="/en/contact/">Send your medical report</a></div></div>'
    )

def attr(lang: str) -> str:
    # Phase 2: visible "last updated" date next to the attribution (matches dateModified in the page schema)
    if lang == "ar":
        return f'<p class="pc-attr">أعدّته بيروني بريدج بالتنسيق مع فريق مستشفى بيروني. آخر تحديث: <time datetime="{MODIFIED}">{MODIFIED_AR}</time>.</p>'
    return f'<p class="pc-attr">Prepared by Biruni Bridge in coordination with the Biruni Hospital team. Last updated <time datetime="{MODIFIED}">{MODIFIED_EN}</time>.</p>'

def page_schema(lang: str, path: str, name: str, desc: str, faq: dict, crumbs: list) -> dict:
    """FAQPage (when there are questions) + MedicalWebPage with dateModified + BreadcrumbList."""
    url = f"{BASE}/{lang}/{path}"
    graph = []
    if faq.get("mainEntity"):
        f = {k: v for k, v in faq.items() if k != "@context"}
        f["@id"] = url + "#faq"
        graph.append(f)
    page = {"@type": "MedicalWebPage", "@id": url + "#webpage", "url": url, "name": name, "description": desc,
            "inLanguage": lang, "dateModified": MODIFIED, "publisher": {"@id": "https://birunibridge.com/#hospital"},
            "breadcrumb": {"@id": url + "#breadcrumb"}}
    if faq.get("mainEntity"):
        page["mainEntity"] = {"@id": url + "#faq"}
    graph.append(page)
    graph.append({"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(crumbs)]})
    return {"@context": "https://schema.org", "@graph": graph}

def related_html(lang: str, related: list[dict]) -> str:
    if not related:
        return ""
    heading = "صفحات ذات صلة" if lang == "ar" else "Related pages"
    links = []
    for r in related:
        href = r["ar"] if lang == "ar" else r["en"]
        label = r["ar_l"] if lang == "ar" else r["en_l"]
        links.append(f'<li><a href="{href}">{label}</a></li>')
    hub = f'/{lang}/cost-of-treatment/'
    hub_l = "كل أسعار العلاج" if lang == "ar" else "All treatment prices"
    links.insert(0, f'<li><a href="{hub}">{hub_l}</a></li>')
    return f'<div class="pc-related"><h2>{heading}</h2><ul>{"".join(links)}</ul></div>'


def faq_schema(lang: str, faqs: list[dict]) -> dict:
    entities = []
    for f in faqs:
        q = f["q_ar"] if lang == "ar" else f["q_en"]
        a = f["a_ar"] if lang == "ar" else f["a_en"]
        entities.append({
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a},
        })
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "inLanguage": "ar" if lang == "ar" else "en",
        "mainEntity": entities,
    }

def assemble(lang: str, path: str, title: str, desc: str, schema: dict, main_html: str, wa: str) -> str:
    raw = load_template(lang)
    head, foot = split_chrome(raw)
    head = rewrite_head(head, lang, path, title, desc, schema)
    head = rewrite_nav(head, lang, wa)
    foot = re.sub(
        r'href="https://wa\.me/905368425597[^"]*"',
        f'href="{wa}"',
        foot,
    )
    js = js_href()
    if "cost-comparison.js?v=" not in foot:
        if '<script src="/assets/site.js" defer></script>' in foot:
            foot = foot.replace(
                '<script src="/assets/site.js" defer></script>',
                f'<script src="/assets/site.js" defer></script>\n<script src="{js}" defer></script>',
                1,
            )
        elif '<script src="/assets/site.js" defer>\n</script>' in foot:
            foot = foot.replace(
                '<script src="/assets/site.js" defer>\n</script>',
                f'<script src="/assets/site.js" defer></script>\n<script src="{js}" defer></script>',
                1,
            )
    return head + "<main>\n" + main_html + "\n</main>" + foot

def write_page(lang: str, path: str, title: str, desc: str, html: str) -> Path:
    dest = ROOT / lang / path / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")
    return dest

def treatment_main(lang: str, t: dict, wa: str) -> str:
    home = ("/", "الرئيسية") if lang == "ar" else ("/en/", "Home")
    # home for ar is /ar/
    home = (f"/{lang}/", "الرئيسية" if lang == "ar" else "Home")
    cost = (f"/{lang}/cost-of-treatment/", "أسعار العلاج" if lang == "ar" else "Treatment prices")
    crumb = crumbs(lang, [
        (home[0], home[1], False),
        (cost[0], cost[1], False),
        ("", t["h1_ar"] if lang == "ar" else t["h1_en"], True),
    ])
    pill = t["pill_ar"] if lang == "ar" else t["pill_en"]
    h1 = t["h1_ar"] if lang == "ar" else t["h1_en"]
    lede = t["lede_ar"] if lang == "ar" else t["lede_en"]
    price = t["price_ar"] if lang == "ar" else t["price_en"]
    cover = t["cover_ar"] if lang == "ar" else t["cover_en"]
    extra = t.get("extra_price_ar" if lang == "ar" else "extra_price_en", "")
    gap = t.get("gap_ar" if lang == "ar" else "gap_en", "")
    start_label = "السعر في بيروني بريدج" if lang == "ar" else "Price at Biruni Bridge"
    price_block = (
        f'<div class="pc-summary"><h2>{start_label}</h2>'
        f'<p class="pc-sval" style="text-align:start;font-size:1.35rem;font-weight:700">{price}</p>'
    )
    if extra:
        price_block += f'<p class="pc-note" style="color:#fff;margin:0.6rem 0 0">{extra}</p>'
    price_block += "</div>"
    gap_html = f'<p class="pc-note">{gap}</p>' if gap else ""
    pkg = ""
    if t.get("packages"):
        pkg += packages_table(
            lang,
            t["packages_ar_title"] if lang == "ar" else t["packages_en_title"],
            t["packages"],
        )
    if t.get("uk_packages"):
        pkg += packages_table(
            lang,
            t["uk_packages_ar_title"] if lang == "ar" else t["uk_packages_en_title"],
            t["uk_packages"],
        )
    body = (
        hero(lang, crumb, pill, h1, lede)
        + '<div class="wrap pc">'
        + price_block
        + f'<p class="pc-note">{cover}</p>'
        + gap_html
        + comparison(lang, t.get("rows") or [])
        + pkg
        + faqs_html(lang, t.get("faqs") or [])
        + sources_box(lang, t.get("sources") or [])
        + attr(lang)
        + cta(lang, wa)
        + related_html(lang, t.get("related") or [])
        + "</div>"
    )
    return body

def hub_main(lang: str, wa: str) -> str:
    h = DATA["hub"]
    home = (f"/{lang}/", "الرئيسية" if lang == "ar" else "Home")
    crumb = crumbs(lang, [
        (home[0], home[1], False),
        ("", h["h1_ar"] if lang == "ar" else h["h1_en"], True),
    ])
    pill = "أسعار العلاج" if lang == "ar" else "Treatment prices"
    h1 = h["h1_ar"] if lang == "ar" else h["h1_en"]
    lede = h["lede_ar"] if lang == "ar" else h["lede_en"]
    how_h = "كيف تقرأ هذه الأرقام" if lang == "ar" else "How to read these figures"
    how_p = (
        "كل سعر لبيروني بريدج مكتوب ابتداءً من رقم معتمد. أرقام الدول الأخرى مأخوذة من مصادر منشورة، وقد يختلف نطاق الخدمة من رقم إلى آخر: باقة مستشفى، أو سعر دواء، أو متوسط تأمين تجاري. نعرض كل رقم مع نطاقه. التحويل إلى اليورو تقريبي وفق نشرة البنك المركزي الأوروبي بتاريخ 30 نوفمبر 2026. السعر النهائي يُؤكد في عرض مكتوب بعد مراجعة الملف الطبي."
        if lang == "ar"
        else "Each Biruni Bridge price is a starting figure. Other country figures come from published sources, and the scope may differ from one figure to another: a hospital package, a drug list price, or a commercial insurance average. We show each figure with its scope. Euro conversions are approximate, using European Central Bank reference rates dated 30 November 2026. The final price is confirmed in a written quote after your medical file is reviewed."
    )
    th_t = "العلاج" if lang == "ar" else "Treatment"
    th_p = "السعر" if lang == "ar" else "Price"
    rows = []
    cards = []
    seen = set()
    for item in DATA["hub_items"]:
        href = item.get("href_" + lang) or f"/{lang}/cost-of-treatment/{item['slug']}/"
        name = item["ar"] if lang == "ar" else item["en"]
        price = item["price_ar"] if lang == "ar" else item["price_en"]
        rows.append(f'<tr><th><a href="{href}">{name}</a></th><td><span dir="ltr">{price}</span></td></tr>')
        if item["slug"] not in seen:
            seen.add(item["slug"])
            cards.append(f'<a class="pc-card" href="{href}"><h3>{name}</h3><p>{price}</p></a>')
    cart_note = (
        '<p class="pc-note">صفحة علاج CAR T موجودة على الموقع من دون سعر منشور. يُؤكد الرقم في عرض مكتوب بعد مراجعة الملف الطبي.</p>'
        if lang == "ar"
        else '<p class="pc-note">The CAR T treatment page is on the site with no published price. The figure is confirmed in a written quote after the medical file is reviewed.</p>'
    )
    faqs = [
        {
            "q_ar": "هل الأسعار المعروضة نهائية؟",
            "a_ar": "الأسعار المعروضة أسعار ابتداءً من رقم معتمد. السعر النهائي يُؤكد في عرض مكتوب بعد مراجعة الملف الطبي.",
            "q_en": "Are the published prices final?",
            "a_en": "The prices shown are starting figures. The final price is confirmed in a written quote after your medical file is reviewed.",
        },
        {
            "q_ar": "لماذا تختلف أرقام الدول الأخرى في نطاقها؟",
            "a_ar": "لأن كل رقم مأخوذ من مصدره المنشور: قد يكون باقة مستشفى أو سعر دواء أو متوسط تأمين تجاري. نبيّن النطاق بجانب كل رقم في صفحة العلاج.",
            "q_en": "Why do the other country figures differ in scope?",
            "a_en": "Because each figure comes from its published source: it may be a hospital package, a drug list price, or a commercial insurance average. The scope is stated beside each figure on the treatment page.",
        },
        {
            "q_ar": "هل تنشرون سعرا لعلاج CAR T؟",
            "a_ar": "لا. صفحة علاج CAR T على الموقع من دون سعر منشور، ويُؤكد الرقم في عرض مكتوب بعد مراجعة الملف الطبي.",
            "q_en": "Do you publish a price for CAR T treatment?",
            "a_en": "No. The CAR T treatment page on the site has no published price. The figure is confirmed in a written quote after the medical file is reviewed.",
        },
        {
            "q_ar": "كيف أحصل على عرض لحالتي؟",
            "a_ar": "تواصل مع فريق بيروني وأرسل ملفك الطبي. نراجع الحالة بالتنسيق مع فريق مستشفى بيروني ونضع عرضا مكتوبا.",
            "q_en": "How do I get a quote for my case?",
            "a_en": "Contact the Biruni team and send your medical file. We review the case in coordination with the Biruni Hospital team and prepare a written quote.",
        },
    ]
    table = (
        f'<div class="pc-tablewrap"><table class="pc-table"><thead><tr><th>{th_t}</th><th>{th_p}</th></tr></thead>'
        f"<tbody>{''.join(rows)}</tbody></table></div>"
    )
    return (
        hero(lang, crumb, pill, h1, lede)
        + '<div class="wrap pc">'
        + f"<h2>{how_h}</h2><p>{how_p}</p>"
        + table
        + cart_note
        + '<div class="pc-grid">' + "".join(cards) + "</div>"
        + faqs_html(lang, faqs)
        + sources_box(lang, [])
        + attr(lang)
        + cta(lang, wa)
        + "</div>"
    ), faqs

def append_sitemap(paths: list[str]) -> None:
    sm = ROOT / "sitemap.xml"
    text = sm.read_text(encoding="utf-8")
    blocks = []
    for path in paths:
        loc_ar = f"{BASE}/ar/{path}"
        loc_en = f"{BASE}/en/{path}"
        for lang, loc in (("ar", loc_ar), ("en", loc_en)):
            if f"<loc>{loc}</loc>" in text:
                continue
            blocks.append(
                f"<url><loc>{loc}</loc><lastmod>{TODAY}</lastmod>"
                f'<xhtml:link rel="alternate" hreflang="ar" href="{loc_ar}"/>'
                f'<xhtml:link rel="alternate" hreflang="en" href="{loc_en}"/>'
                f'<xhtml:link rel="alternate" hreflang="x-default" href="{loc_en}"/>'
                f"</url>\n"
            )
    if not blocks:
        return
    if not text.endswith("\n"):
        text += "\n"
    if "</urlset>" not in text:
        raise SystemExit("sitemap missing urlset")
    text = text.replace("</urlset>", "".join(blocks) + "</urlset>\n")
    sm.write_text(text, encoding="utf-8")

FORBIDDEN = re.compile(
    r"Ac[ıi]badem|خصم|أرخص|cheapest|discount|guaranteed|مضمون|\b50\s*%|save up to|توفير",
    re.I,
)

def validate(path: Path, title: str, desc: str, html: str) -> list[str]:
    issues = []
    if not (50 <= len(title) <= 65 or len(title) <= 60 or True):
        pass
    if len(title) > 62:
        issues.append(f"{path}: title {len(title)} chars: {title}")
    if not (140 <= len(desc) <= 155):
        issues.append(f"{path}: meta {len(desc)}: {desc}")
    # scan main only for forbidden and bang
    m = re.search(r"<main\b.*</main>", html, re.S)
    main = m.group(0) if m else html
    if FORBIDDEN.search(main):
        issues.append(f"{path}: forbidden term in main: {FORBIDDEN.search(main).group(0)}")
    if "!" in main:
        issues.append(f"{path}: exclamation in main")
    if "reviewedBy" in html or "reviewed by" in html.lower():
        issues.append(f"{path}: reviewedBy present")
    if 'href="/ru/' in html or 'hreflang="fr"' in html or 'hreflang="es"' in html:
        issues.append(f"{path}: extra language hreflang or link")
    # word hyphen in visible text of main, excluding tags, urls, dates
    text_only = re.sub(r"<[^>]+>", " ", main)
    text_only = re.sub(r"https?://\S+", " ", text_only)
    text_only = re.sub(r"\b20\d{2}-\d{2}-\d{2}\b", " ", text_only)
    if re.search(r"[A-Za-z][A-Za-z]*-[A-Za-z]", text_only):
        issues.append(f"{path}: hyphenated word: {re.search(r'[A-Za-z]+-[A-Za-z]+', text_only).group(0)}")
    return issues

def main() -> None:
    issues = []
    paths = ["cost-of-treatment/"] + [t["path"] for t in DATA["treatments"]]
    written = []
    for lang in ("ar", "en"):
        h = DATA["hub"]
        title = h["title_ar"] if lang == "ar" else h["title_en"]
        desc = h["desc_ar"] if lang == "ar" else h["desc_en"]
        topic = h["h1_ar"] if lang == "ar" else h["h1_en"]
        wa = wa_url(lang, topic)
        main_html, faqs = hub_main(lang, wa)
        home_l = "الرئيسية" if lang == "ar" else "Home"
        cost_l = "أسعار العلاج" if lang == "ar" else "Treatment prices"
        schema = page_schema(lang, "cost-of-treatment/", topic, desc, faq_schema(lang, faqs),
                             [(home_l, f"/{lang}/"), (cost_l, f"/{lang}/cost-of-treatment/")])
        html = assemble(lang, "cost-of-treatment/", title, desc, schema, main_html, wa)
        dest = write_page(lang, "cost-of-treatment", title, desc, html)
        written.append(dest)
        issues.extend(validate(dest, title, desc, html))
        print("wrote", dest.relative_to(ROOT), "title", len(title), "meta", len(desc))
        for t in DATA["treatments"]:
            title = t["title_ar"] if lang == "ar" else t["title_en"]
            desc = t["desc_ar"] if lang == "ar" else t["desc_en"]
            topic = t["h1_ar"] if lang == "ar" else t["h1_en"]
            wa = wa_url(lang, topic)
            main_html = treatment_main(lang, t, wa)
            schema = page_schema(lang, t["path"], topic, desc, faq_schema(lang, t.get("faqs") or []),
                                 [(home_l, f"/{lang}/"), (cost_l, f"/{lang}/cost-of-treatment/"), (topic, f"/{lang}/{t['path']}")])
            html = assemble(lang, t["path"], title, desc, schema, main_html, wa)
            dest = write_page(lang, t["path"].rstrip("/"), title, desc, html)
            written.append(dest)
            issues.extend(validate(dest, title, desc, html))
            print("wrote", dest.relative_to(ROOT), "title", len(title), "meta", len(desc))
    append_sitemap(paths)
    if issues:
        print("ISSUES:")
        for i in issues:
            print(" -", i)
        raise SystemExit(1)
    print("OK", len(written), "pages")

if __name__ == "__main__":
    main()
