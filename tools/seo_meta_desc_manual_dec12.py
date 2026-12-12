#!/usr/bin/env python3
"""Hand-written meta descriptions (Ahrefs 2026-12-12) for pages the automatic extender could not fit."""
import html, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
NEW = {
 "en/patient-journey/index.html": "From inquiry and report review to plan, quote, visa, travel, treatment and follow-up at home, coordinated with the Biruni University Hospital team.",
 "ur/contact/index.html": "Biruni Bridge کی بین الاقوامی مریضوں کی ٹیم سے واٹس ایپ، ای میل یا فارم کے ذریعے رابطہ کریں۔ کوآرڈینیٹر آپ کی زبان بولتے ہیں اور رپورٹس وصول کرتے ہیں۔",
 "ur/medical-centers/breast-health/index.html": "چھاتی کے حالات اور چھاتی کے کینسر کی شناخت، تشخیص اور کثیر شعبہ علاج، منصوبہ ٹیومر بورڈ بناتا ہے۔ استنبول میں Biruni یونیورسٹی ہسپتال کی ٹیم کے ساتھ۔",
 "ur/international-insurance/index.html": "بین الاقوامی انشورنس کے ساتھ کام، پیشگی منظوری اور تحریری لاگت کے تخمینے، Biruni یونیورسٹی ہسپتال میں۔ اپنی انشورنس پالیسی اور طبی رپورٹس ہمیں بھیجیں۔",
 "es/faq/index.html": "Respuestas sobre informes, planes, coste/costo, visado/visa, estancia, seguimiento y terapia celular CAR-T. Revisión inicial gratuita del expediente.",
 "es/news/index.html": "Páginas breves sobre la diferencia entre terapia génica y CAR-T y sobre la terapia génica en Turquía. La revisión inicial del expediente es gratuita.",
 "fr/legal/privacy/index.html": "Comment Biruni Bridge traite les données personnelles conformément à la loi turque KVKK. Le premier examen de votre dossier médical est gratuit.",
 "fa/legal/cookies/index.html": "کوکی‌ها و فناوری‌های مشابه در وب‌سایت Biruni Bridge، کاربرد هر کدام و روش تغییر انتخاب شما. با هماهنگی تیم بیمارستان دانشگاه Biruni در استانبول ترکیه.",
 "tr/check-up/index.html": "Yurt dışından check-up: yaş ve öyküye göre düzenlenen tek bir ziyaret, İstanbul’daki Biruni Üniversitesi Hastanesi ekibiyle koordinasyon içinde.",
 "tr/medical-centers/index.html": "İstanbul’daki Biruni Üniversitesi Hastanesi’ndeki uzmanlıklar ve merkezler. Tıbbi dosyanın ilk incelemesi ücretsizdir. Koordinatörler dilinizi konuşur.",
 "tr/medical-centers/hematology/index.html": "Kan hastalıkları ve kan kanseri değerlendirmesi, kemik iliği nakli programıyla bağlantılıdır. Koordinatörler dilinizi konuşur ve dosyanızı ekibe iletir.",
}
for p, new in NEW.items():
    L = len(new)
    if not 140 <= L <= 155: print("SKIP", p, L); continue
    s = open(p, encoding="utf-8").read(); head = s.split("</head>")[0]
    t = [x for x in re.findall(r"<meta\b[^>]*>", head) if re.search(r'\bname="description"', x)][0]
    old_raw = re.search(r'content="([^"]*)"', t).group(1); old = html.unescape(old_raw)
    if len(old) >= 110: continue
    new_raw = html.escape(new, quote=True).replace("&#x27;", "'")
    s = s.replace('content="' + old_raw + '"', 'content="' + new_raw + '"').replace(json.dumps(old, ensure_ascii=False), json.dumps(new, ensure_ascii=False))
    open(p, "w", encoding="utf-8").write(s); print("ok", p, L)
