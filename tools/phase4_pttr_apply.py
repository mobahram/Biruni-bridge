#!/usr/bin/env python3
"""Apply tools/phase4_rules_pttr.py to pt, tr and the root index.html / 404.html. Zulola block masked. Idempotent."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import phase3_localize as L, phase4_rules_pttr as R
for lang, rules in (('pt', R.PT), ('tr', R.TR), ('ur', R.UR)):
    print(lang, len(L.run(lang, rules)), 'files changed')
print('root', L.run('', R.ROOT, ['index.html', '404.html']))
if L.SKIPPED: print('wa texts left as is (encoding):', len(L.SKIPPED))
