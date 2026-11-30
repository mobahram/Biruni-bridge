#!/usr/bin/env python3
"""Add Phase 1 decision pages to the related-pages strip of the CAR-T and BMT hub pages (ar, en). Idempotent.
Default: only /ar/car-t-cell-therapy-turkey/ (the other three hubs are single-line files also edited by the open phase0 PR).
Run with --all after the phase0 PR is merged to link the remaining hubs."""
import re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import phase1_ar, phase1_en
C = {'ar': phase1_ar.PAGES, 'en': phase1_en.PAGES}
HUBS = {
  'car-t-cell-therapy-turkey': ['is-car-t-available-in-turkey', 'car-t-treatment-journey-turkey', 'car-t-side-effects-crs-icans', 'car-t-vs-bmt-vs-chemotherapy', 'car-t-cost-turkey', 'second-opinion-turkey'],
  'bone-marrow-transplant-turkey': ['hla-matching-bone-marrow-donor', 'pediatric-bone-marrow-transplant-turkey', 'car-t-vs-bmt-vs-chemotherapy', 'bone-marrow-transplant-cost-turkey', 'second-opinion-turkey'],
}
ALL = '--all' in sys.argv
for lang in ('ar', 'en'):
    for hub, slugs in HUBS.items():
        f = f'{lang}/{hub}/index.html'
        if not ALL and f != 'ar/car-t-cell-therapy-turkey/index.html': continue
        s = open(f, encoding='utf-8').read()
        m = re.search(r'<div class="qa-rel">(.*?)</div>', s, re.S)
        inner = re.sub(r'<a href="/%s/car-t-bmt-cost-turkey/">[^<]*</a>' % lang, '', m.group(1))  # replaced combined cost page
        add = ''.join(f'<a href="/{lang}/{sl}/">{C[lang][sl]["crumb"]}</a>' for sl in slugs if f'href="/{lang}/{sl}/"' not in inner)
        if not add and inner == m.group(1): continue
        s = s[:m.start(1)] + add + inner + s[m.end(1):]
        open(f, 'w', encoding='utf-8').write(s)
        print('linked', f)
