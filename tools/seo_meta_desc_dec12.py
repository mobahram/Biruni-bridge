#!/usr/bin/env python3
"""Ahrefs audit 2026-12-12: lengthen meta descriptions under 110 characters to 140-155 characters
by adding one or two factual sentences in the page language. Updates og:/twitter:description and the
JSON-LD description when they held the same old text. Idempotent (only touches descriptions < 110)."""
import glob, html, itertools, os, re, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
POOL = {
 "en": ["Coordinated with the Biruni University Hospital team in Istanbul.", "Biruni Bridge works with the Biruni University Hospital team in Istanbul.", "The initial review of a medical file is free.", "Send your reports and a coordinator who speaks your language replies.", "Coordinators speak your language."],
 "ar": ["بالتنسيق مع فريق مستشفى بيروني الجامعي في إسطنبول.", "مراجعة الملف الطبي الأولى مجانية.", "أرسل تقاريرك ويتواصل معك منسق يتحدث لغتك.", "تعمل بيروني بريدج بالتنسيق مع فريق مستشفى بيروني الجامعي في إسطنبول.", "منسقون يتحدثون لغتك."],
 "ru": ["В координации с командой университетской больницы Бируни в Стамбуле.", "Первичный просмотр медицинских документов бесплатный.", "Отправьте документы, и координатор ответит на вашем языке.", "Координаторы говорят на вашем языке."],
 "es": ["En coordinación con el equipo del Hospital Universitario Biruni en Estambul.", "La revisión inicial del expediente médico es gratuita.", "Envíe sus informes y un coordinador le responderá en su idioma.", "Coordinadores en su idioma."],
 "fr": ["En coordination avec l’équipe de l’hôpital universitaire Biruni à Istanbul.", "Le premier examen du dossier médical est gratuit.", "Envoyez vos documents et un coordinateur vous répond dans votre langue.", "Des coordinateurs parlent votre langue."],
 "ur": ["استنبول میں Biruni یونیورسٹی ہسپتال کی ٹیم کے ساتھ ہم آہنگی میں۔", "میڈیکل فائل کا ابتدائی جائزہ مفت ہے۔", "اپنی رپورٹس بھیجیں، آپ کی زبان بولنے والا کوآرڈینیٹر جواب دے گا۔", "کوآرڈینیٹر آپ کی زبان بولتے ہیں۔"],
 "fa": ["با هماهنگی تیم بیمارستان دانشگاه Biruni در استانبول.", "بررسی اولیهٔ پروندهٔ پزشکی رایگان است.", "مدارک خود را بفرستید تا هماهنگ‌کننده‌ای به زبان شما پاسخ دهد.", "هماهنگ‌کننده‌ها به زبان شما صحبت می‌کنند."],
 "pt": ["Em coordenação com a equipe do Hospital Universitário Biruni em Istambul.", "A análise inicial do arquivo médico é gratuita.", "Envie seus relatórios e um coordenador responde no seu idioma.", "Coordenadores falam o seu idioma."],
 "tr": ["İstanbul’daki Biruni Üniversitesi Hastanesi ekibiyle koordinasyon içinde.", "Tıbbi dosyanın ilk incelemesi ücretsizdir.", "Raporlarınızı gönderin, dilinizi konuşan bir koordinatör yanıt verir.", "Koordinatörler dilinizi konuşur."],
}
END = {"ar": "۔.؟!", "ur": "۔.؟", "fa": ".؟"}
def extend(old, lang):
    base = old.strip()
    if base[-1] not in ".!?…" + END.get(lang, ""): base += "۔" if lang == "ur" else "."
    pool = POOL[lang]; best = None
    for n in (1, 2, 3):
        for combo in itertools.permutations(range(len(pool)), n):
            if n > 1 and 0 in combo and 1 in combo: continue
            cand = base + " " + " ".join(pool[i] for i in combo)
            if 140 <= len(cand) <= 155:
                score = (n, sum(combo))
                if best is None or score < best[0]: best = (score, cand)
        if best: return best[1]
    return None
n = 0; failed = []
for p in glob.glob("*/**/*.html", recursive=True):
    lang = p.split("/")[0]
    if lang not in POOL or "/thank-you/" in p or p.endswith("404.html"): continue
    s = open(p, encoding="utf-8").read(); head = s.split("</head>")[0]
    if re.search(r'<meta[^>]+name="robots"[^>]+noindex', head): continue
    tags = [t for t in re.findall(r"<meta\b[^>]*>", head) if re.search(r'\bname="description"', t)]
    if not tags: continue
    m = re.search(r'content="([^"]*)"', tags[0]); old_raw = m.group(1); old = html.unescape(old_raw)
    if len(old) >= 110: continue
    new = extend(old, lang)
    if not new: failed.append((p, len(old))); continue
    new_raw = html.escape(new, quote=True).replace("&#x27;", "'")
    s = s.replace('content="' + old_raw + '"', 'content="' + new_raw + '"')
    s = s.replace(json.dumps(old, ensure_ascii=False), json.dumps(new, ensure_ascii=False))
    open(p, "w", encoding="utf-8").write(s); n += 1
print("descriptions lengthened:", n, "failed:", failed)
