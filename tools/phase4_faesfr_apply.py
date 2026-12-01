#!/usr/bin/env python3
"""Apply tools/phase4_rules_faesfr.py to fa, es and fr with the phase3_localize engine. Zulola block masked. Idempotent."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import phase3_localize as L, phase4_rules_faesfr as R
for lang, rules in (('fa', R.FA), ('es', R.ES), ('fr', R.FR)):
    print(lang, len(L.run(lang, rules)), 'files changed')
if L.SKIPPED: print('wa texts left as is (encoding):', len(L.SKIPPED))
