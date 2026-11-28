#!/usr/bin/env python3
"""Lee reels.json y genera reels/data/<nombre>.js (animación) y .json (música)."""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(here, 'reels.json'), encoding='utf8'))
os.makedirs(os.path.join(here, 'reels', 'data'), exist_ok=True)
for n, r in R.items():
    r['name'] = n; r['cuts'] = [{'f': f, 'i': i} for f, i in r['hits']]
    r['seg'] = sorted({0, r['total']} | {f for f, _ in r['hits']})
    assert r['cta'] % r['bf'] == 0 and r['b0'] % r['bf'] == 0, n
    open(os.path.join(here, 'reels', 'data', n + '.js'), 'w', encoding='utf8').write('window.REEL=' + json.dumps(r, ensure_ascii=False) + ';')
    json.dump(r, open(os.path.join(here, 'reels', 'data', n + '.json'), 'w', encoding='utf8'), ensure_ascii=False)
print('reels:', ', '.join(R))
