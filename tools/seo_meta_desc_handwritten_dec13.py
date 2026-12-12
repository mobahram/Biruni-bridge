#!/usr/bin/env python3
"""Hand-written meta descriptions (2026-12-13). Replaces the template-extended descriptions from
seo_meta_desc_dec12.py with page-specific text of 140-155 characters. Keeps og:description,
twitter:description and JSON-LD description in sync when they held the same text. Idempotent."""
import html, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
NEW = json.load(open("tools/seo_meta_desc_handwritten_dec13.json", encoding="utf-8"))
done = 0
for key, new in NEW.items():
    p = "index.html" if key == "__root__" else key.rstrip("/") + "/index.html"
    assert 140 <= len(new) <= 155, (key, len(new))
    s = open(p, encoding="utf-8").read(); head = s.split("</head>")[0]
    t = [x for x in re.findall(r"<meta\b[^>]*>", head) if re.search(r'\bname="description"', x)][0]
    old_raw = re.search(r'content="([^"]*)"', t).group(1); old = html.unescape(old_raw)
    if old == new: continue
    new_raw = html.escape(new, quote=True).replace("&#x27;", "'")
    s = s.replace('content="' + old_raw + '"', 'content="' + new_raw + '"')
    s = s.replace(json.dumps(old, ensure_ascii=False), json.dumps(new, ensure_ascii=False))
    open(p, "w", encoding="utf-8").write(s); done += 1
print("descriptions replaced:", done)
