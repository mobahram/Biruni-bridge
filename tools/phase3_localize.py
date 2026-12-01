#!/usr/bin/env python3
"""Phase 3 language pass: apply tools/phase3_rules.py to ru, fr, ur, fa pages.
Rules run on page text, attributes, JSON-LD and the decoded wa.me ?text= messages.
The Zulola block (<!--hm:zulola-->…<!--/hm:zulola-->) is never touched. Idempotent.
Run from the repo root: python3 tools/phase3_localize.py"""
import glob, os, re, sys, urllib.parse as up
sys.path.insert(0, os.path.dirname(__file__))
import phase3_rules as R

def compile_rules(rules):
    out = []
    for old, new in rules:
        if old.startswith('re:'): out.append((re.compile(old[3:], re.M), new))
        else: out.append((re.compile(re.escape(old)), new.replace('\\', '\\\\')))
    return out

def apply(text, rules):
    for rx, new in rules: text = rx.sub(new, text)
    return text

WA = re.compile(r'(https://wa\.me/\d+\?text=)([^"\'\s>]+)')
def fix_wa(m, rules):
    enc = m.group(2)
    dec = up.unquote(enc)
    safe = ''.join(c for c in "()'*!,:/;=&+$@" if c in enc)
    if up.quote(dec, safe=safe) != enc:
        SKIPPED.append(dec); return m.group(0)       # unknown encoding: leave as is
    new = apply(dec, rules)
    return m.group(1) + (up.quote(new, safe=safe) if new != dec else enc)

SKIPPED = []
ZUL = re.compile(r'<!--hm:zulola-->.*?<!--/hm:zulola-->', re.S)
def run(lang, rules, files=None):
    rules = compile_rules(rules); changed = []
    for p in files or sorted(glob.glob(f'{lang}/**/*.html', recursive=True)):
        s = open(p, encoding='utf8').read()
        keep = ZUL.findall(s)
        t = ZUL.sub('\x00ZUL\x00', s)
        t = WA.sub(lambda m: fix_wa(m, rules), t)
        parts = re.split(r'(https://wa\.me/\d+\?text=[^"\'\s>]+)', t)
        t = ''.join(x if i % 2 else apply(x, rules) for i, x in enumerate(parts))
        for z in keep: t = t.replace('\x00ZUL\x00', z, 1)
        if t != s:
            open(p, 'w', encoding='utf8').write(t); changed.append(p)
    return changed

if __name__ == '__main__':
    for lang, rules in (('ru', R.RU), ('fr', R.FR), ('ur', R.UR), ('fa', R.FA), ('es', R.ES)):
        c = run(lang, rules); print(lang, len(c), 'files changed')
    if SKIPPED: print('wa texts left as is (encoding):', len(SKIPPED))
