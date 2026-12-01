#!/usr/bin/env python3
"""Apply tools/phase3_rules_aren.py (ar, en, ru) with the phase3_localize engine. Zulola block masked. Idempotent."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import phase3_localize as L, phase3_rules_aren as R
for lang, rules in (('ar', R.AR), ('en', R.EN), ('ru', R.RU)):
    print(lang, len(L.run(lang, rules)), 'files changed')
print('ru doctors og:title', L.run('ru', R.RU_DOCTORS, ['ru/doctors/index.html']))
if L.SKIPPED: print('wa texts left as is (encoding):', len(L.SKIPPED))
