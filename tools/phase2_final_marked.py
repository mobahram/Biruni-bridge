"""Mohamed t835u: remove the marked paragraphs. Idempotent.
1. embryo-freezing (9 langs): delete the answer under q4 (frozen vs fresh transfer), keep the heading; drop that Question from FAQPage.
2. treatment-portfolio: remove the entity sentence from the intro, keep the page description.
"""
import re, json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for l in ['ar', 'en', 'ru', 'fr', 'fa', 'ur', 'es', 'tr', 'pt']:
    f = f'{l}/news/embryo-freezing/index.html'
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<h2 id="q4">(.*?)</h2>', s)
    q = m.group(1)
    s = re.sub(r'(<h2 id="q4">.*?</h2>).*?(?=<h2)', r'\1', s, count=1, flags=re.S)
    def fix(mm):
        body = mm.group(1)
        if '"FAQPage"' not in body: return mm.group(0)
        d = json.loads(body)
        def walk(n):
            if isinstance(n, dict):
                if n.get('@type') == 'FAQPage':
                    n['mainEntity'] = [x for x in n['mainEntity'] if x.get('name') != json.loads('"%s"' % q.replace('"', '\\"')) and x.get('name') != q.replace('&#x27;', "'")]
                for v in n.values(): walk(v)
            elif isinstance(n, list):
                for v in n: walk(v)
        walk(d)
        compact = '\n' not in body.strip()
        out = json.dumps(d, ensure_ascii=False, separators=(',', ':')) if compact else '\n' + json.dumps(d, ensure_ascii=False, indent=2) + '\n'
        return '<script type="application/ld+json">' + out + '</script>'
    s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix, s, flags=re.S)
    open(f, 'w', encoding='utf-8').write(s)
INTRO = {
 'ar': 'تعرض هذه الصفحة علاجات المستشفى وخدماته حسب التخصص، ويمكنك أيضًا تحميل الدليل بصيغة PDF.',
}
for l in ['ar', 'en', 'ru', 'fr', 'fa', 'ur', 'es']:
    f = f'{l}/treatment-portfolio/index.html'
    s = open(f, encoding='utf-8').read()
    def rep(m):
        t = m.group(2)
        if l in INTRO: t = INTRO[l]
        elif t.startswith('Biruni Bridge'):
            t = re.split(r'(?<=[.۔])\s+', t, maxsplit=1)[1]
        return m.group(1) + t + m.group(3)
    s = re.sub(r'(</h1>\s*<p>)(.*?)(</p>)', rep, s, count=1, flags=re.S)
    open(f, 'w', encoding='utf-8').write(s)
