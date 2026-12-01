#!/usr/bin/env python3
"""Phase 3: one French form for the generic «send your medical report» CTA, matching
AR «أرسل تقريرك الطبي» and EN «Send your medical report»: «Envoyez votre rapport médical».
Page-specific CTAs keep their wording; only the verb/pronoun is aligned (Envoyez + vous).
Only link/button text nodes change (wa.me numbers and prefilled texts untouched). The Zulola
block is never touched. Idempotent. Run from the repo root."""
import collections, glob, re
CANON = 'Envoyez votre rapport médical'
MAP = {
  'Envoyer mon rapport': CANON,
  'Envoyer votre rapport': CANON,
  'Envoyer votre dossier médical': CANON,
  'Envoyer votre rapport médical': CANON,
  'Envoyer votre rapport médical via WhatsApp': CANON + ' via WhatsApp',
  'Envoyer vos comptes rendus via WhatsApp': CANON + ' via WhatsApp',
  'Envoyer vos rapports pour un avis oncologique': 'Envoyez vos rapports pour un avis oncologique',
  'Envoyez les documents pour un examen chirurgical': 'Envoyez vos documents pour un examen chirurgical',
  'Envoyez les documents pour un examen de radiothérapie': 'Envoyez vos documents pour un examen de radiothérapie',
  'Envoyez les documents pour un examen d’imagerie': 'Envoyez vos documents pour un examen d’imagerie',
  'Contacter l’équipe Biruni': 'Contactez l’équipe Biruni',
}
ZUL = re.compile(r'<!--hm:zulola-->.*?<!--/hm:zulola-->', re.S)
SVG = r'<svg\b(?:(?!</svg>).)*</svg>'
RX = re.compile(r'(<(a|button)\b[^>]*>(?:\s*%s)?\s*)(%s)(\s*(?:%s\s*)?</\2>)'
                % (SVG, '|'.join(sorted(map(re.escape, MAP), key=len, reverse=True)), SVG), re.S)
count = collections.Counter(); files = 0
for p in sorted(glob.glob('fr/**/*.html', recursive=True)):
    s = open(p, encoding='utf8').read()
    keep = ZUL.findall(s); t = ZUL.sub('\x00Z\x00', s)
    def rep(m):
        count[m.group(3)] += 1
        return m.group(1) + MAP[m.group(3)] + m.group(4)
    t = RX.sub(rep, t)
    for z in keep: t = t.replace('\x00Z\x00', z, 1)
    if t != s: open(p, 'w', encoding='utf8').write(t); files += 1
for k, n in count.most_common(): print(n, k, '->', MAP[k])
print(files, 'files')
