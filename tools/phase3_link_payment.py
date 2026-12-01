#!/usr/bin/env python3
"""Phase 3: link /ru|fa/how-to-pay/ from the payment answers on international-insurance, patient-journey
and faq (visible answer only; JSON-LD answers stay as they are). Idempotent."""
import re
L = {'ru': ('Подробнее: ', 'Как оплатить лечение'), 'fa': ('بیشتر: ', 'پرداخت هزینهٔ درمان چگونه است؟')}
Q = {'ru': {'international-insurance': 'Сколько стоит лечение?', 'patient-journey': 'Как оплачивать?', 'faq': 'Сколько стоит лечение?'},
     'fa': {'international-insurance': 'هزینهٔ درمان چقدر است؟', 'patient-journey': 'پرداخت چگونه است؟', 'faq': 'هزینهٔ درمان چقدر است؟'}}
for lang, pages in Q.items():
    for page, q in pages.items():
        p = f'{lang}/{page}/index.html'; s = open(p, encoding='utf8').read()
        if f'href="/{lang}/how-to-pay/"' in s: continue
        rx = re.compile(r'(<summary>%s(?:<svg.*?</svg>)?</summary>\s*<p>)(.*?)(</p>)' % re.escape(q), re.S)
        m = rx.search(s)
        assert m, (p, q)
        add = f' {L[lang][0]}<a href="/{lang}/how-to-pay/">{L[lang][1]}</a>{"" if lang == "fa" and L[lang][1].endswith("؟") else "."}'
        s = s[:m.end(2)] + add + s[m.end(2):]
        open(p, 'w', encoding='utf8').write(s); print(p)
# visible Persian word order on the insurance page: «سه روشن راه» -> «سه راه روشن»
p = 'fa/international-insurance/index.html'; s = open(p, encoding='utf8').read()
t = s.replace('سه <span>روشن</span> راه', 'سه راه <span>روشن</span>').replace('سه روشن راه', 'سه راه روشن')
if t != s: open(p, 'w', encoding='utf8').write(t); print(p, 'word order')
